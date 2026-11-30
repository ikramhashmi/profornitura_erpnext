# profornitura_erpnext

profornitura_erpnext is a custom Frappe app for ProFornitura Italia SRL that automates public procurement (MEPA, CONSIP, SINTEL). It adds a Bid Manager dashboard to ERPNext with AI modules that help decide on tenders, read tender documents, draft content, and track timelines, plus PEC and FatturaPA integration.

## Features

- Bid Manager dashboard for managing tenders
- AutoDecision AI to help decide whether to bid on a tender
- Doc AI for reading tender documents
- Content AI for drafting tender content
- Timeline AI for tracking tender deadlines
- PEC and FatturaPA integration

## Tech stack

- Python, Frappe Framework 15, ERPNext
- Frappe doctypes in the bid_manager module

## Setup

This is a Frappe app, so install it with bench into an existing Frappe/ERPNext site:

```bash
bench get-app https://github.com/ikramhashmi/profornitura_erpnext.git
bench --site your-site install-app profornitura_erpnext
```

## Run

Start the bench and open the site in your browser:

```bash
bench start
```

Then open the Bid Manager workspace in ERPNext.
