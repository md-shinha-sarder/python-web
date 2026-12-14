# Northstar — Python website

A responsive, multi-page website built entirely in Python with Streamlit. The Home, About, and Contact views are Python functions; contact submissions are validated by Python and stored in SQLite using the schema in `schema.sql`.

## Run locally

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

Open [http://localhost:8501](http://localhost:8501). By default, the SQLite database is created at `data/northstar.sqlite3`. Set `DATABASE_PATH` to use a different location.

## Deployment and database persistence

This version uses Streamlit rather than Flask, so it is not a Vercel serverless app. Deploy it to a host that supports long-running Streamlit processes. For example, on a persistent web service with an attached disk:

- Build command: `pip install -r requirements.txt`
- Start command: `streamlit run app.py --server.address 0.0.0.0 --server.port $PORT`
- Attach a persistent disk and set `DATABASE_PATH` to a file on that disk, such as `/var/data/northstar.sqlite3`.

SQLite is suitable for a single app instance on persistent storage. For multiple app instances or higher write volume, use a managed database and adapt the persistence layer accordingly. Do not rely on an ephemeral deployment filesystem for contact messages.

## Project structure

```text
.
├── app.py          # Streamlit UI and page navigation
├── database.py     # SQLite persistence and validation
├── schema.sql      # Contact message table and index
├── requirements.txt
└── .gitignore
```
