# Ten searches that work

Each file is the input for one run. Paste it into the JSON tab of [Career Site Jobs API](https://apify.com/rulestamp/career-site-jobs-api), hand it to the [Python example](../python/new_and_closed_jobs.py), or put it into the body of the [n8n workflow](../n8n/new-and-closed-jobs.json). Every one stops at 50 jobs, so it costs $0.061 at most.

What came back is from one try each on 26 December 2026, on our own machine. Your day will differ, that is the point of it.

| File | The question, ready to run on Apify | What came back |
|---|---|---|
| [software-engineering-internships-2027.json](software-engineering-internships-2027.json) | [Software engineering internships 2027: only the new ones, every day](https://apify.com/rulestamp/career-site-jobs-api/examples/software-engineering-internships-2027) | 50 internships from 40 employers, 40 with pay, about a minute |
| [job-board-feed-new-and-closed-jobs.json](job-board-feed-new-and-closed-jobs.json) | [Job board feed: new jobs in, closed jobs out, every morning](https://apify.com/rulestamp/career-site-jobs-api/examples/job-board-feed-new-and-closed-jobs) | 23 nursing and care jobs from 13 employers after asking 154, 15 with pay, 86 s |
| [visa-sponsorship-jobs-uk.json](visa-sponsorship-jobs-uk.json) | [Visa sponsorship jobs in the UK, checked against the register of sponsors](https://apify.com/rulestamp/career-site-jobs-api/examples/visa-sponsorship-jobs-uk) | 50 jobs from 33 employers, all licensed sponsors on the Home Office register, 53 s |
| [visa-sponsorship-jobs-netherlands.json](visa-sponsorship-jobs-netherlands.json) | [Visa sponsorship jobs in the Netherlands at recognised sponsors](https://apify.com/rulestamp/career-site-jobs-api/examples/visa-sponsorship-jobs-netherlands) | 50 jobs from 30 employers, 3 ads say yes, 47 are silent and the employer is a recognised sponsor, 17 s |
| [companies-hiring-sales-reps.json](companies-hiring-sales-reps.json) | [Companies hiring SDRs and BDRs in the last two weeks, one line each](https://apify.com/rulestamp/career-site-jobs-api/examples/companies-hiring-sales-reps) | 50 companies, one ad each, 49 of the ads a week old or younger, 17 s |
| [monitor-company-career-pages.json](monitor-company-career-pages.json) | [Watch the career pages of the companies you care about](https://apify.com/rulestamp/career-site-jobs-api/examples/monitor-company-career-pages) | 50 jobs from 5 companies that had more than 2,000 open, 28 s |
| [remote-jobs-with-salary-in-us-dollars.json](remote-jobs-with-salary-in-us-dollars.json) | [Remote jobs with salary, all converted to US dollars](https://apify.com/rulestamp/career-site-jobs-api/examples/remote-jobs-with-salary-in-us-dollars) | 50 jobs from 32 employers, all with pay, 17 s |
| [teamtailor-jobs-api.json](teamtailor-jobs-api.json) | [Teamtailor jobs: every open job from the career pages you list](https://apify.com/rulestamp/career-site-jobs-api/examples/teamtailor-jobs-api) | 50 jobs from 5 career pages, 4 with pay, 19 s |
| [personio-jobs-api.json](personio-jobs-api.json) | [Personio jobs: open positions from German company career pages](https://apify.com/rulestamp/career-site-jobs-api/examples/personio-jobs-api) | 50 positions from 5 career pages, none with pay, 9 s |
| [oracle-recruiting-hotel-jobs.json](oracle-recruiting-hotel-jobs.json) | [Hotel jobs at Hilton and IHG, read from their Oracle career sites](https://apify.com/rulestamp/career-site-jobs-api/examples/oracle-recruiting-hotel-jobs) | 50 jobs at Hilton and IHG, 28 with pay, 30 s |

"Pay" means the ad states it. Where an ad says nothing about pay, the column stays empty and nothing is guessed.

Rulestamp is not connected to the employers, job systems or registers named here. The jobs are read from the employers' own public career pages.
