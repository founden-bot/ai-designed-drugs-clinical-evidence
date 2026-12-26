#!/usr/bin/env python3
"""Check this dataset against its sources yourself. Python 3.9 or later, no packages needed.

  python3 verify.py --trials     compare every trial's status and enrollment with ClinicalTrials.gov today
  python3 verify.py --quotes     open every source page and look for the quoted sentence, word for word
  python3 verify.py --quotes --role ai_designed     only one group

A quote is reported as found, not found, or could not open. Some sites refuse scripts, and PDF sources need the
`pdftotext` program (from poppler): open those pages in a browser to check them.
"""
import argparse
import concurrent.futures
import csv
import gzip
import html
import json
import pathlib
import re
import shutil
import subprocess
import unicodedata
import urllib.parse
import urllib.request

HERE = pathlib.Path(__file__).parent
DATA = next((p for p in (HERE / "data" / "ai_role_of_drugs.csv", HERE / "ai_role_of_drugs.csv") if p.exists()), HERE / "ai_role_of_drugs.csv")
AGENT = "Mozilla/5.0 (compatible; dataset-verify/1.0)"


def words(text):
    """Lower case, one kind of quote mark and dash, single spaces: the words themselves must match exactly."""
    text = unicodedata.normalize("NFKC", html.unescape(text)).replace("\u00ad", "").replace("\u200b", "")
    return re.sub(r"[\W_]+", " ", text).strip().lower()


def page_versions(raw):
    if raw[:4] == b"%PDF":
        if not shutil.which("pdftotext"):
            raise RuntimeError("PDF, and pdftotext is not installed")
        for extra in ([], ["-layout"]):
            yield subprocess.run(["pdftotext", *extra, "-", "-"], input=raw, capture_output=True).stdout.decode("utf8", "ignore")
        return
    text = raw.decode("utf8", "ignore")
    body = re.sub(r"(?is)<(script|style|noscript)[^>]*>.*?</\1>", " ", text)
    yield re.sub(r"(?s)<[^>]+>", " ", body)
    yield re.sub(r"(?s)<[^>]+>", "", body)
    yield text


def fetch(url):
    # Papers in Europe PMC are read through its open full-text service.
    pmc = re.search(r"ncbi\.nlm\.nih\.gov/(?:pmc/)?articles/(PMC\d+)", url)
    if pmc:
        url = f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmc[1]}/fullTextXML"
    paper = re.search(r"europepmc\.org/article/(\w+)/(\w+)", url)
    if paper:
        query = urllib.parse.urlencode({"query": f"EXT_ID:{paper[2]} AND SRC:{paper[1]}", "resultType": "core", "format": "json"})
        return json.dumps(json.loads(_read(f"https://www.ebi.ac.uk/europepmc/webservices/rest/search?{query}")), ensure_ascii=False).encode()
    return _read(url)


def _read(url):
    request = urllib.request.Request(url, headers={"User-Agent": AGENT, "Accept": "*/*", "Accept-Encoding": "gzip"})
    with urllib.request.urlopen(request, timeout=60) as response:
        raw = response.read(40_000_000)
        return gzip.decompress(raw) if response.headers.get("Content-Encoding") == "gzip" else raw


def check_quote(row):
    parts = [words(p) for p in re.split(r"\s*(?:\.\.\.|\u2026)\s*", row["quote"]) if words(p)]
    try:
        for text in page_versions(fetch(row["source_url"])):
            page = words(text)
            if all(part in page for part in parts):
                return "found"
        return "not found"
    except Exception as error:  # a refused or missing page is reported, never counted as a mismatch
        return f"could not open ({str(error)[:60]})"


def quotes(rows):
    with concurrent.futures.ThreadPoolExecutor(8) as pool:
        results = list(pool.map(check_quote, rows))
    for row, result in zip(rows, results):
        if result != "found":
            print(f"{result:<14} {row['drug']}: {row['source_url']}")
    print(f"\n{results.count('found')} of {len(rows)} quotes found word for word, {results.count('not found')} not found, "
          f"{sum(r.startswith('could') for r in results)} pages could not be opened.")


def trials(rows):
    rows = [r for r in rows if r["nct_id"]]
    live = {}
    for start in range(0, len(rows), 100):
        query = urllib.parse.urlencode({
            "filter.ids": ",".join(r["nct_id"] for r in rows[start:start + 100]),
            "fields": "NCTId,OverallStatus,EnrollmentCount", "pageSize": 100,
        })
        for study in json.loads(fetch(f"https://clinicaltrials.gov/api/v2/studies?{query}"))["studies"]:
            section = study["protocolSection"]
            live[section["identificationModule"]["nctId"]] = (
                section["statusModule"].get("overallStatus", ""),
                str(section.get("designModule", {}).get("enrollmentInfo", {}).get("count", "")),
            )
    changed = 0
    for row in rows:
        now = live.get(row["nct_id"])
        then = (row["trial_status"], row["enrollment"])
        if now != then:
            changed += 1
            print(f"{row['drug']} {row['nct_id']}: {then} on {row['registry_read_on']}, now {now}")
    print(f"\n{len(rows) - changed} of {len(rows)} trials unchanged since this file was written.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--trials", action="store_true")
    parser.add_argument("--quotes", action="store_true")
    parser.add_argument("--role", help="only this ai_role, for example ai_designed")
    args = parser.parse_args()
    with DATA.open(newline="", encoding="utf8") as handle:
        table = [r for r in csv.DictReader(handle) if not args.role or r["ai_role"] == args.role]
    if not (args.trials or args.quotes):
        parser.print_help()
    if args.trials:
        trials(table)
    if args.quotes:
        quotes(table)
