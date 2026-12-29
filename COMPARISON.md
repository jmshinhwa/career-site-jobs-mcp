# One question, three job tools, one night

We make the first of these tools, so read our column twice.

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
