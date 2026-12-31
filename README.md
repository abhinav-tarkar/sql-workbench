# SQL Workbench: Indian payments data

[![Live](https://img.shields.io/badge/Results_page-open-a8b08c?style=flat-square&logo=github&logoColor=black)](https://abhinav-tarkar.github.io/sql/) ![Python](https://img.shields.io/badge/Python-3-3776AB?style=flat-square&logo=python&logoColor=white) ![No dependencies](https://img.shields.io/badge/dependencies-none-success?style=flat-square) ![SQLite](https://img.shields.io/badge/SQLite-built--in-003B57?style=flat-square&logo=sqlite&logoColor=white) [![License: MIT](https://img.shields.io/badge/license-MIT-blue?style=flat-square)](LICENSE)

Learn and practise SQL on real Indian card and UPI numbers. Four small tables, six worked examples and eight exercises with answers, covering joins, CTEs and window functions. Runs on SQLite with nothing to install.

[Portfolio](https://abhinav-tarkar.github.io/) · [Live lab](https://abhinav-tarkar.github.io/sql/) · [Dataset](https://github.com/abhinav-tarkar/india-payments-data)

![Queries and results](docs/screenshot.png)


**[Open the live lab](https://abhinav-tarkar.github.io/sql/):** run and change every query in your browser, and let the eight exercises check your answer. Its source is `page/`; `python build_page.py` refreshes its data. The website holds an identical copy, so change it here first.

## Quick start

You need [Python 3](https://www.python.org/downloads/). SQLite comes built into Python, so there is nothing else to install.

```bash
git clone https://github.com/abhinav-tarkar/sql-workbench.git
cd sql-workbench
python3 run.py                  # builds portfolio.db and runs the worked examples
python3 run.py solutions.sql    # runs the exercise answers
```

On Windows, use `python` instead of `python3`.

**Write your own queries:** put them in a new `.sql` file and run `python3 run.py my_queries.sql`, or open `portfolio.db` in a SQL tool (below) and type them there.

Then open `portfolio.db` in [DB Browser for SQLite](https://sqlitebrowser.org/) or any SQL tool.

> **The CSV files here are copies.** They come from [india-payments-data](https://github.com/abhinav-tarkar/india-payments-data), the one place to change a number. A check fails if a copy is edited by hand, and every Monday a pull request brings in new rows.

## Tables

| Table | Rows | What it holds |
| --- | --- | --- |
| `card_monthly` | Jan–Oct 2026 | Credit cards outstanding (millions) and spend (₹ lakh crore) |
| `issuer_apr2026` | 3 issuers | Spend, cards and YoY spend growth, April 2026 |
| `upi_monthly` | Jan–Nov 2026 | UPI volume (billions) and value (₹ lakh crore) |
| `ombudsman_fy25` | 5 categories | Share of RBI Ombudsman complaints, FY25 |

Units: 1 lakh crore = ₹10¹², 1 crore = ₹10⁷.

## Exercises

Try each one before opening `solutions.sql`.

1. List the months where UPI processed more than 23 billion transactions.
2. What was the average monthly credit card spend from January to October 2026?
3. Which month had the highest spend per card?
4. Calculate month-on-month growth in UPI volume. *(Hint: `LAG`)*
5. Join the UPI and card tables. In which months did UPI move more than 14.5× the value of card spend?
6. Show the running total of cards added since January. *(Hint: `FIRST_VALUE`)*
7. What share of the three issuers' combined spend did each issuer have in April 2026? *(Hint: `SUM() OVER ()`)*
8. Find the three months with the smallest average UPI payment.

## Worked examples (`queries.sql`)

Spend per card with month-on-month change · net cards added · months where the base grew but usage fell (CTE) · issuer ranking with `RANK()` · UPI average ticket vs card spend (join) · complaint categories with a running share.

---

Part of [Abhinav Kumar Tarkar's product portfolio](https://abhinav-tarkar.github.io/). Figures are compiled from public RBI and NPCI releases as reported in the press; every row links to its source. Product proposals are my own and do not reflect any employer's plans.
