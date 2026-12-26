# Career site jobs for Claude, Cursor and other AI agents

One line connects your assistant to open jobs from company career sites: search by job title and place, get pay in your currency, the apply link and, on every row, what the ad or the official sponsor list says about a visa.

There is no server to run here. This repository only holds the connection to [Career Site Jobs API](https://apify.com/rulestamp/career-site-jobs-api) on Apify, through Apify's own MCP address. You need an Apify account. Its free plan is enough to try: a job costs $0.0012, a run $0.001 to start, so 100 jobs are $0.121.

## Connect

**Claude Code**

```bash
claude mcp add --transport http career-jobs "https://mcp.apify.com?tools=rulestamp/career-site-jobs-api"
```

**Cursor**, in `.cursor/mcp.json`

```json
{ "mcpServers": { "career-jobs": { "url": "https://mcp.apify.com?tools=rulestamp/career-site-jobs-api" } } }
```

Sign in to Apify when asked. Other clients that speak MCP over HTTP take the same address.

## Then ask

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

## Compared with two others

The same question in three tools, one night, and where ours loses comes first: [COMPARISON.md](COMPARISON.md).

## Good to know

- One job posted for a hundred cities is one row and one charge.
- Pay from any country also comes in your currency, with the European Central Bank's rate and its day in the row.
- It reads Oracle Recruiting, Greenhouse, Lever, Ashby, Teamtailor, Recruitee, Personio and a part of Workable: 12,700 employers with 601,940 open job ads, counted 24 to 26 December 2026. Workday and SAP are not in it.
- A licence means an employer may sponsor. It is not a promise for this job.

Made by Rulestamp. Not connected to Apify's staff, to any government or to the employers listed.
