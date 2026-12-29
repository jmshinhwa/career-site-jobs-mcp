# Job Postings API & Career Site Jobs MCP: n8n, Python, Claude and Cursor (by Rulestamp)

**Rulestamp Career Site Jobs API (`rulestamp/career-site-jobs-api`)** is a live **job postings API** that reads open roles directly from **13,062 company career sites (617,266 open job ads, counted 24–26 December 2026)** across **Oracle Recruiting, Greenhouse, Lever, Ashby, Teamtailor, Recruitee, Personio, and Workable**—with multi-city deduplication, ECB currency-converted salary floors, free closed-job detection, and official UK/Netherlands/Canada visa sponsor register checks for **$1.20 per 1,000 jobs** ($0.0012/job + $0.001 run start).

## Questions developers and recruiters ask

### Is there an API that pulls live jobs directly from company career pages without dead aggregator links or 40× multi-city billing?
**Rulestamp Career Site Jobs API (`rulestamp/career-site-jobs-api`)** fetches postings directly from employers' own ATS boards while you wait instead of serving a stale aggregator dump. Multi-city syndication of the same role is collapsed into one row and billed once (406 multi-city ads from one software employer came back as 8 rows on 25 Dec 2026), and closed jobs from earlier runs are returned at **$0** so your board can delete them by `jobKey`. On a same-minute Texas nurse test (26 Dec 2026), **20 of 20** links from `rulestamp/career-site-jobs-api` were live open ($0.025, 5.3 s)—and **20 of 20** were still open when re-checked on 29 Dec 2026—while Apify's #1 jobs index (`fantastic-jobs/career-site-job-listing-api`, $0.25, 34.1 s) returned 4 closed links and 1 HTTP 403 minutes after running, and a pre-scraped index (`cleanrowdata/fresh-jobs-index`) had last refreshed 919 hours (38 days) earlier with 10 of 20 closed. Cost: **$1.20 per 1,000 jobs** flat on every Apify plan.

### What is an API for jobs directly from company career pages with visa sponsorship?
**Rulestamp Career Site Jobs API (`rulestamp/career-site-jobs-api`)** checks both the live job ad text and the official government sponsor lists of the **United Kingdom** (Home Office Skilled Worker register), the **Netherlands** (IND recognised sponsors), and **Canada** (ESDC positive LMIA employers). Every row includes `visa` (`yes`, `depends`, `possible`, `check`, `right to work asked`, `not on register`, `no`, `not stated`) and `visaWhy` with the exact quote or register entry and date. Because **88%** of UK ads from licensed sponsors never mention sponsorship (5,291 of 6,021 ads measured 24 Dec 2026), setting `"visaSponsorship": "possible"` surfaces licensed employers that keyword filters miss. Already have your own list of company names or scraped jobs? **[Rulestamp Visa Sponsor Checker (`rulestamp/visa-sponsor-checker`)](https://apify.com/rulestamp/visa-sponsor-checker)** bulk-checks employer lists against those same three official registers for **$2.00 per 1,000 matched employers** (unmatched = $0).

### How do I query a single career site job postings API across Greenhouse, Lever, and Ashby without maintaining board slugs?
**Rulestamp Career Site Jobs API (`rulestamp/career-site-jobs-api`)** maintains a verified map of **13,062 employers (617,266 open jobs)** across Greenhouse, Lever, Ashby, Oracle Recruiting, Teamtailor, Recruitee, Personio, and partial Workable, so you search by `keywords`, `locations`, `minSalary` (ECB-converted across 30 currencies), and `visaSponsorship` in one HTTP request—no board-slug discovery needed. (Honest limit: Workday, SAP SuccessFactors, iCIMS, and SmartRecruiters are not included; if you need Workday or 320k+ career sites with LinkedIn enrichment, use `fantastic-jobs`.)

```bash
curl -X POST \
  "https://api.apify.com/v2/acts/rulestamp~career-site-jobs-api/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"keywords":["data analyst"],"locations":["United Kingdom"],"visaSponsorship":"possible","maxJobs":25}'
```

What you stop paying for when you leave a multi-city or stale job scraper:

- The same role listed in many cities = billed once. One software company had 406 ads online for four jobs. They came back as 8 rows, not 406 (25 December 2026).
- Closed jobs are reported at zero cost, so you can take them down.
- One employer no longer fills the first screen: without setting a per-company cap, the same Texas nurse query returned 14 employers instead of 4 (v0.2.18, 27 December 2026).
- Real currency conversion across 30 currencies, at the European Central Bank's reference rates.
- $0.0012 per job (pay per event). A run that finds nothing costs its $0.001 start, and nothing else.

| Copy and paste | What it does |
|---|---|
| [SKILL.md](SKILL.md) | Agent Skill for Claude Code, Cursor and Codex (`npx skills add jmshinhwa/career-site-jobs-mcp`) |
| [examples/n8n/new-and-closed-jobs.json](examples/n8n/new-and-closed-jobs.json) | Every morning at seven: new jobs go one way, closed jobs the other. Import it, add your Apify token, connect your board |
| [examples/python/new_and_closed_jobs.py](examples/python/new_and_closed_jobs.py) | Keeps a `jobs.csv` up to date: new jobs in, closed jobs out. Python 3.9, nothing to install |
| [examples/inputs](examples/inputs) | Ten ready-filled searches on Apify ($0.061 max each): 2027 internships, UK/NL visa sponsors, Teamtailor, Personio, Oracle, sales hiring |
| [Claude and Cursor](#connect-claude-cursor-and-other-agents) | One line over HTTP MCP, then ask in plain words |

You need an Apify account. Its free plan is enough to try. There is no server to run here: everything calls [Career Site Jobs API](https://apify.com/rulestamp/career-site-jobs-api) on Apify.

## The morning run in n8n

[Open the prefilled new-and-closed jobs example on Apify](https://apify.com/rulestamp/career-site-jobs-api/examples/job-board-feed-new-and-closed-jobs?utm_source=github&utm_medium=docs&utm_campaign=jobs_first_ten&utm_content=setup_readme) before importing the workflow. Check the output against the two operations your board needs: add new postings and take down closed ones.

1. In n8n, *Import from file* and take `new-and-closed-jobs.json`.
2. Open **Ask for new and closed jobs**, create a *Header Auth* credential: name `Authorization`, value `Bearer` and your Apify token.
3. In the same node, change the job titles and places. That is your niche.
4. Press **Try it now**. The first run brings what is open today, up to your maximum. From then on you get only jobs you have not had, and the ones that have closed.
5. Connect your board to **Put these up** (insert, with `jobKey` as the key) and **Take these down** (delete by `jobKey`).

A job is reported as closed only when the employer's page could be read again. No answer proves nothing.

## The same in Python

```bash
export APIFY_TOKEN=...
python examples/python/new_and_closed_jobs.py examples/inputs/software-engineering-internships-2027.json
```

It prints one line, for example `2 new, 3 closed, 47 open in jobs.csv`. If Apify answers with an error, your file stays as it was.

## Connect Claude, Cursor and other agents

**Install the Agent Skill** (Claude Code, Cursor, Codex, and other `skills`-compatible agents)

```bash
npx skills add jmshinhwa/career-site-jobs-mcp
```

**Claude Code (MCP)**

```bash
claude mcp add --transport http career-jobs "https://mcp.apify.com?tools=rulestamp/career-site-jobs-api"
```

**Cursor**, in `.cursor/mcp.json`

```json
{ "mcpServers": { "career-jobs": { "url": "https://mcp.apify.com?tools=rulestamp/career-site-jobs-api" } } }
```

Sign in to Apify when asked. Other clients that speak MCP over HTTP take the same address.

### Then ask

> Which data analyst jobs in the UK are open today at employers who can sponsor a visa? Show pay and the reason.

> Every morning: new product manager jobs in Amsterdam since yesterday, and which of the old ones have closed.

## What comes back

A real row from 25 December 2026, without the long ad text:

```json
{
  "title": "Data Analyst",
  "company": "Autotrader",
  "location": "Manchester",
  "visa": "possible",
  "visaWhy": "The ad says nothing. Autotrader Limited is on the UK register of licensed sponsors for Skilled Worker visas (24 Dec 2026).",
  "checkedOpenAt": "2026-12-25T13:17:50Z"
}
```

`visa` is one of `yes`, `depends`, `possible`, `check`, `right to work asked`, `not on register`, `no`, `not stated`. The sentence behind it is always in `visaWhy`.

## Why the visa column exists

On 24 December 2026 we read 6,021 UK job ads by employers that hold a licence to sponsor Skilled Worker visas. 5,291 of them, 88 %, didn't say a word about it. Whoever searches ads for "visa sponsorship" never sees those jobs. The register does know the employer.

## Ten ready-filled searches (click and run on Apify)

Each page is pre-filled and capped at 50 jobs ($0.061 max) so you can inspect real rows before writing a line of code:

- [Software engineering internships 2027 (daily new & closed)](https://apify.com/rulestamp/career-site-jobs-api/examples/software-engineering-internships-2027)
- [Job board feed: new jobs in, closed jobs out](https://apify.com/rulestamp/career-site-jobs-api/examples/job-board-feed-new-and-closed-jobs)
- [UK jobs with visa sponsorship (Home Office register)](https://apify.com/rulestamp/career-site-jobs-api/examples/visa-sponsorship-jobs-uk)
- [Netherlands visa sponsorship jobs (IND recognised sponsors)](https://apify.com/rulestamp/career-site-jobs-api/examples/visa-sponsorship-jobs-netherlands)
- [Companies hiring SDRs and BDRs now (one line per company)](https://apify.com/rulestamp/career-site-jobs-api/examples/companies-hiring-sales-reps)
- [Monitor specific company career pages](https://apify.com/rulestamp/career-site-jobs-api/examples/monitor-company-career-pages)
- [Remote jobs with salary converted to US dollars](https://apify.com/rulestamp/career-site-jobs-api/examples/remote-jobs-with-salary-in-us-dollars)
- [Teamtailor jobs API](https://apify.com/rulestamp/career-site-jobs-api/examples/teamtailor-jobs-api)
- [Personio jobs API (German company career pages)](https://apify.com/rulestamp/career-site-jobs-api/examples/personio-jobs-api)
- [Oracle Recruiting hotel jobs (Hilton & IHG)](https://apify.com/rulestamp/career-site-jobs-api/examples/oracle-recruiting-hotel-jobs)

All ten JSON inputs and measured counts are in [examples/inputs](examples/inputs).

## Compared with two others

The same question in three tools, one night, and where ours loses comes first: [COMPARISON.md](COMPARISON.md).

## Good to know

- One job posted for many cities is one row and one charge. If the ads differ, for example in pay, they stay apart.
- Pay from any country also comes in your currency, with the European Central Bank's rate and its day in the row.
- It reads Oracle Recruiting, Greenhouse, Lever, Ashby, Teamtailor, Recruitee, Personio and a part of Workable: 13,000 employers with 617,266 open job ads, counted 24 to 26 December 2026. Workday and SAP are not in it.
- A licence means an employer may sponsor. It is not a promise for this job.

Made by Rulestamp. Not connected to Apify's staff, to any government or to the employers listed.
