"""Keep a jobs file up to date: new jobs go in, closed jobs come out.

    export APIFY_TOKEN=...          # console.apify.com > Settings > API & Integrations
    python new_and_closed_jobs.py ../inputs/software-engineering-internships-2027.json

Python 3.9 or later, nothing to install. The first run fills jobs.csv up to your maximum, every later run adds jobs you have not had and takes closed ones out.
A job costs $0.0012, a run $0.001 to start. Closed jobs are free.
"""
import csv
import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path

URL = os.environ.get("JOBS_URL", "https://api.apify.com/v2/acts/rulestamp~career-site-jobs-api/run-sync-get-dataset-items")
FILE = Path("jobs.csv")
COLUMNS = ["jobKey", "title", "company", "location", "salary", "visa", "postedAt", "applyBy", "applyUrl"]


def ask(question):
    """One run. Apify waits up to five minutes for it and answers with the rows."""
    request = urllib.request.Request(URL, data=json.dumps(question).encode(), method="POST", headers={
        "Content-Type": "application/json", "Authorization": "Bearer " + os.environ["APIFY_TOKEN"]})
    try:
        with urllib.request.urlopen(request, timeout=320) as answer:
            return json.load(answer)
    except urllib.error.HTTPError as error:
        sys.exit(f"Apify said {error.code}: {error.read().decode('utf-8', 'replace')[:300]}\nYour file was not touched.")


def main():
    if len(sys.argv) != 2 or not os.environ.get("APIFY_TOKEN"):
        sys.exit(__doc__)
    question = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    question["onlyNew"] = True

    jobs = {}
    if FILE.exists():
        with FILE.open(encoding="utf-8", newline="") as old:
            jobs = {row["jobKey"]: row for row in csv.DictReader(old)}

    new = closed = 0
    for row in ask(question):
        if row.get("change") == "closed":
            closed += jobs.pop(row["jobKey"], None) is not None
        else:
            new += row["jobKey"] not in jobs
            jobs[row["jobKey"]] = {name: row.get(name) or "" for name in COLUMNS}

    with FILE.open("w", encoding="utf-8", newline="") as out:
        writer = csv.DictWriter(out, COLUMNS)
        writer.writeheader()
        writer.writerows(sorted(jobs.values(), key=lambda job: job["postedAt"], reverse=True))
    print(f"{new} new, {closed} closed, {len(jobs)} open in {FILE}")


if __name__ == "__main__":
    main()
