# One question, same minute: Rulestamp vs #1 and two other career-site job APIs

We make **Rulestamp Career Site Jobs API (`rulestamp/career-site-jobs-api`)**, so read our column twice.

## Head-to-head with #1 (`fantastic-jobs/career-site-job-listing-api`), 49 seconds apart

**The question:** `"nurse"`, `"Texas"`, 20 rows with salary (our minimum set to `$80,000`; `#1` has no minimum-salary field so `hasSalary: true` was used). Both run on Apify's free plan on **26 December 2026** (`05:02:51Z` and `05:03:40Z`), open-link status checked 4 minutes later and re-checked live on **29 December 2026**.

| Metric | `rulestamp/career-site-jobs-api` (ours) | `fantastic-jobs/career-site-job-listing-api` (#1, 1,671 users/30d) |
| --- | ---: | ---: |
| **Price for this 20-job run (Free/Starter)** | **$0.025** ($1.20 / 1,000 flat) | **$0.25** ($12.00 / 1,000 Free/Starter; $6 Silver; $4 Gold) |
| **Open links 4 min after run (26 Dec)** | **20 / 20 open** | 15 page opens, **4 already "no longer available"**, 1 HTTP 403 |
| **Open links re-checked 3 days later (29 Dec)** | **20 / 20 open** | 17 open, **2 "no longer available"**, 1 HTTP 403 |
| **Runtime** | **5.3 seconds** | 34.1 seconds |
| **Rows meeting ≥ $80,000/yr** | **20 / 20** (exact `minSalary` + ECB conversion) | **8 / 20** (no `minSalary` field; 12 rows were $39k–$75k/yr) |
| **Exact duplicate job rows billed twice** | **0** (multi-city duplicates collapsed) | **3 pairs** (6 of 20 rows duplicated same role/employer/pay) |
| **Employers in 20 rows** | **14** in v0.2.18 (up from 3 in v0.2.16 after employer round-robin fix) | 6 (Hireology, SuccessFactors, CareerPlug, OracleCloud, ClearCompany, Jobvite) |
| **Visa field** | Text evidence (`visaWhy`) + UK/NL/CA official sponsor registers | `ai_visa_sponsorship` boolean (`False` on all 20 rows; no register) |
| **ATS coverage (where #1 wins)** | **8 ATS, 13,062 employers, 617,266 ads** (no Workday/SuccessFactors/iCIMS) | **106 ATS, 320,000+ career sites** + 58 AI/LinkedIn-enriched fields |

**Where we win:** 10× lower cost on Free/Starter ($1.20 vs $12.00 per 1,000), 20/20 live-verified open links (and closed jobs returned free on daily runs), exact currency-converted salary floors, zero duplicate billing, and UK/NL/CA government sponsor register evidence.

**Where #1 wins — and the one step that closes our gap fastest:** `#1` covers 106 ATS platforms (320,000+ career sites) and adds 58 AI/LinkedIn fields. Notice that 4 of `#1`'s 20 Texas nurse rows (`Ascension`) live on **Oracle Cloud**, an ATS we already support, and 17 of factpipe's missing UK jobs below live on **Workable**. Our next release (`map_1228`, verified locally at **15,153 boards / 715,738 ads**, held for our 8–9 January trial review) adds +1,862 Workable boards (+98,472 ads) and we are expanding US healthcare/enterprise Oracle Recruiting coverage next.

---

## Earlier test: "data analyst", United Kingdom, 40 jobs (three tools, one night)

**The question:** "data analyst", United Kingdom, at most 40 jobs. Three tools on Apify that read company career sites, one run each, between 00:56 and 01:48 on 26 December 2026 (Korean time), on Apify's free plan.

[Open our Actor on Apify](https://apify.com/rulestamp/career-site-jobs-api?utm_source=github&utm_medium=docs&utm_campaign=jobs_first_ten&utm_content=bench_comparison) and enter `data analyst` in the Console input, `United Kingdom`, and a maximum of `40` jobs to try this search today. Open an application link and inspect the reason behind any sponsorship result you would show to an applicant.

## Where ours loses

*These numbers are from that night. Since then we have read 359 more employers on Workable. On 26 December at 13:11 (Korean time) ours, asked again on Apify without the limit, had **32 of factpipe's 40 jobs instead of 19**, and 34 of yugenox's 40 as before. Of the eight still missing, one is on Workday, two belong to employers on Oracle we don't have yet, and five have a title our rule leaves out, like "Senior BI Analyst". The other two tools were not asked again.*

- **21 of factpipe's 40 jobs are not in ours**, even when ours runs without the limit of 40. 17 of them sit on Workable, where we have read only 259 employers so far, because Workable asked us to go slower. One is on Workday, which we don't read. Two are employers on Oracle we don't have yet. One is a "Performance Analyst", which our title rule does not count as a data analyst.
- **6 of yugenox's 40 are not in ours.** Two are employers we don't have yet. Two have titles our rule leaves out, "Portfolio Data Operations Analyst" and "Data Center Energy Analyst". One was posted after we last read that employer. One is a paid research study on a board with thousands of them, which we leave out unless you ask for it.
- **factpipe also looks at the department.** Five of its 40 came that way, for example a "Senior BI Analyst". Ours looks at the title, or at the whole ad if you ask for it.

## The numbers

| | Career Site Jobs API (ours) | yugenox, ATS Jobs Search | factpipe, Career Site Jobs API |
| --- | ---: | ---: | ---: |
| Seconds | 19 | 70 | 87 |
| Charged | $0.049 | $0.08 | $0.29 |
| Jobs returned | 40 | 40 | 40 |
| Both words in the title | 40 | 40 | 35 |
| Jobs with pay | 12 | 2 | 6 |
| Jobs with a visa answer | 40 | 0 | 2 |
| Posted before June 2026 | 0 | 1 | 3 |

yugenox was run with its switch for ad texts off. It may find more pay with the texts. It has no visa column.

Charged is the whole bill, the start of the run included. A visa answer is what the ad says or, if the ad is silent, what the official UK sponsor list says about the employer. "Not on the list" counts as an answer too, a licence is not a promise, and our rules can misread an ad: that is why the sentence stands in the row.

## Who has whose jobs

| | in ours, run without the limit |
| --- | ---: |
| yugenox's 40 | 34 |
| factpipe's 40 | 19 |

Without the limit ours returned 56 jobs, on our own computer, a few minutes after the other runs. 34 of the 56 are among yugenox's 40 and 19 among factpipe's 40. That does not mean the others lack the rest: both were stopped at 40, so nobody can tell from this.

## Three things we noticed while reading the rows

- One employer in factpipe's list is called "hdhe". The ad behind it is from **Sainsbury's**. The letters are the address of its career site.
- yugenox lists a job in Sydney among those for the United Kingdom.
- The oldest ad came from factpipe: 25 April 2025.

## What we changed in ours after that night

- A minimum pay is now counted in your currency, with the European Central Bank's rate of the last working day. Before, 60,000 meant 60,000 of whatever the ad was written in.
- We read all 370 sentences behind a "yes" to sponsoring on our map. 28 were no yes at all and 42 had a condition. Mended, and "only ads that say yes" is now a choice of its own.
- "At most so many per employer" counts the employer, not each of its job boards.
- "Up to £65,000" was shown as "from £65,000" when the ad named only one amount: 543 of 64,192 ads with money in them. Mended.
- When an employer's career page is closed for maintenance, the run now says whose, instead of leaving a silent gap.

## What this comparison cannot tell

One question, one country, one night. A slow run is not a slow tool, and all three change every week. Prices are those of the free plan. The rows of all three runs are kept, and if you make one of these tools and something here is wrong, open an issue: we run it again.
