# Support Reporting Demo

A sanitised demo of a support reporting automation: SLA compliance, resolution times and root-cause trends.

**Live demo:** https://sergiosoares1983.github.io/support-reporting-demo/

> **All data is randomly generated.** This repo contains no real customers, tickets, credentials or company code.

## Problem

Weekly support reporting meant manually pulling data from the ticketing system and messaging platform. It was slow and inconsistent, and it took time away from fixing the causes of repeat incidents.

## Approach

- Pull ticket data through a REST API (mocked in this demo).
- Calculate SLA compliance, mean time to resolve by priority, top root causes and customers with the most breaches.
- Use an AI tool to draft a short summary of the trends. A person reviews it before it is sent to anyone.

## What's in this repo

| File | What it does |
|---|---|
| `index.html` | Interactive dashboard. Open it in a browser or use the live demo link. Filter by priority and generate new dummy data. |
| `support_report_demo.py` | Python version of the same logic. Prints a markdown report in the terminal. |

## Run the Python script

Requires Python 3.8 or newer. No extra packages needed.

```bash
python support_report_demo.py
```

## Notes

- The ticket source is a mock. In a real setup it would be replaced by an API client, with the token read from an environment variable and never stored in the code.
- The AI summary step is a placeholder in the Python script and rule-based text in the HTML page.
- Built as a generic example of my approach to support reporting. It is not company code.

## Author

Sergio Soares: IT Support / Technical Support Engineer
[LinkedIn](https://linkedin.com/in/sergio-soares-513b42140)
