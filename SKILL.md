---
name: career-site-jobs-api
description: Pull live, deduplicated open job postings directly from 13,062 company career sites (Greenhouse, Lever, Ashby, Oracle Recruiting, Teamtailor, Recruitee, Personio, Workable) via Rulestamp's Apify Job Postings API or MCP, with ECB currency-normalized salary floors, daily new/closed job tracking, and UK/Netherlands/Canada official visa sponsor register checks. Use when a user asks for live open jobs, a LinkedIn/Indeed jobs scraper alternative, daily job board feeds, hiring signals by company, or visa-sponsored roles with verifiable evidence.
---

# Job Postings API: Career Site Jobs & Visa Sponsorship Check (by Rulestamp)

Read open jobs live from employers' own ATS career pages instead of stale aggregator indexes. Every multi-city duplicate of the same role is merged into one row and billed once ($0.0012/job, $0.001 actor start); closed jobs on scheduled `onlyNew` runs are reported free.

## Connect via MCP (recommended)

- **Claude Code:**
  ```bash
  claude mcp add --transport http career-jobs "https://mcp.apify.com?tools=rulestamp/career-site-jobs-api"
  ```
- **Cursor / Windsurf (`.cursor/mcp.json`):**
  ```json
  { "mcpServers": { "career-jobs": { "url": "https://mcp.apify.com?tools=rulestamp/career-site-jobs-api" } } }
  ```
- **Direct REST API (Python / curl / n8n):**
  `POST https://api.apify.com/v2/acts/rulestamp~career-site-jobs-api/run-sync-get-dataset-items`
  with header `Authorization: Bearer <APIFY_TOKEN>`.

## Core input fields

| Field | Type | How to use it well |
|---|---|---|
| `keywords` | `string[]` | Exact role titles (e.g. `["software engineer intern", "data analyst"]`). Title boundaries are enforced so `"nurse"` does not return Nursery staff and `"intern"` does not return International roles. |
| `excludeKeywords` | `string[]` | Keep adjacent trades out (e.g. `["nursery", "veterinary", "dental"]` for clinical nursing). |
| `locations` | `string[]` | Country, state, or city names (e.g. `["United Kingdom"]`, `["Texas"]`, `["Netherlands"]`). |
| `onlyNew` | `boolean` | Turn on for scheduled daily feeds: returns only newly posted roles (`change: "new"`) and previously seen roles that disappeared (`change: "closed"`, free). |
| `postedWithinDays` | `integer` | Limit to recent postings (e.g. `7`, `14`, `30`). |
| `visaSponsorship` | `string` | `"any"`, `"yes"` (only ads explicitly offering sponsorship), or `"possible"` (ad offers sponsorship, or ad is silent and employer is on the official UK Home Office / Dutch IND / Canadian LMIA register). |
| `minSalary` + `payCurrency` | `number` + `string` | Filter by annualized pay converted across 30 currencies at the ECB reference rate (e.g. `minSalary: 80000`, `payCurrency: "USD"`). |
| `maxJobsPerCompany` | `integer` | Cap rows per employer (even when omitted, v0.2.18 cycles across employers so one house does not fill the table). |
| `maxJobs` | `integer` | Hard cost ceiling (e.g. `50` costs at most `$0.061`). |

## How to interpret the output truthfully

1. **Visa column (`visa` + `visaWhy`):** Always quote `visaWhy` to the user. `"possible"` means the job ad did not mention visas, while the employer holds a sponsor licence on the official register (`sponsorRegisterName`). A licence is not a guarantee for a specific role.
2. **Multi-city deduplication:** One role posted in 40 cities returns as one row with every city in `allLocations`, billed once.
3. **Closed jobs:** A job is marked `change: "closed"` only when the employer's career page responded cleanly and the listing was gone. Unreachable pages are never reported as closed.
4. **Honest scope limits:** Covers 13,062 employers (617,266 open ads, counted 24–26 Dec 2026) across Oracle Recruiting, Greenhouse, Lever, Ashby, Teamtailor, Recruitee, Personio, and Workable. Does **not** cover Workday or SAP SuccessFactors. For US visa history, there is no employer register check—only what the ad text itself states.

## Ready-to-run examples

All ten tested JSON inputs live in `examples/inputs/` and as pre-filled one-click runs on Apify (`https://apify.com/rulestamp/career-site-jobs-api/examples/`), alongside a morning n8n workflow (`examples/n8n/new-and-closed-jobs.json`) and a zero-dependency Python CSV sync script (`examples/python/new_and_closed_jobs.py`).
