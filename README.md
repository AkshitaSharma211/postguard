# PostGuard

A blog publishing platform that checks every post before it can be published.

**Stack:** FastAPI · SQLite · Alembic · React · Axios · OpenAPI Generator

## Setup

Needs Python 3.10+ and Node.js 20.19+ or 22.12+ (Java only to regenerate the SDK).

**Windows**

```bat
setupdev.bat
runapplication.bat
```

**macOS / Linux**

```bash
python3 -m venv env && source env/bin/activate
pip install -r requirements.txt
pip install ./sdk
alembic upgrade head      # creates the SQLite database
python main.py
```

In a second terminal:

```bash
cd frontend && npm install && npm start
```

App: http://localhost:3000 · API docs: http://localhost:8000/docs

**Sample data** (optional, run once after setup, with `env` active)

```bash
python -c "import sqlite3; c = sqlite3.connect('postguard.db'); c.executescript(open('seed_data.sql').read())"
```

## How it works

`draft → approved → published`, or `draft → flagged`

| Rule | A post is flagged if |
|---|---|
| Length | content is under 50 or over 2000 characters |
| Banned words | a listed word appears (whole words only) |
| Capitals | over 70% of letters are capitals (at least 10 letters) |
| Tone | it has `!!!` or an aggressive phrase |

All failed rules are shown together. Tone detection is a rule-based simulation of AI.

## Design decisions

- Short drafts can be saved; rules run on submit.
- Flagged posts cannot be resubmitted, as there is no edit endpoint.
- Published posts are read-only.
- Errors: 404 (not found), 409 (wrong status), 422 (invalid input).

## Tests and SDK

```bash
pytest
python sdk_example.py     # API must be running
```

Regenerate the SDK:

```bash
npx @openapitools/openapi-generator-cli generate -i http://localhost:8000/openapi.json -g python -o sdk --package-name moderation_sdk
```

## Project structure

| Path | Contents |
|---|---|
| `app/` | database, model, schemas, moderation rules, routes |
| `main.py` | starts the API |
| `alembic/`, `alembic.ini` | database migrations |
| `seed_data.sql` | sample posts |
| `tests/` | rule and API tests |
| `frontend/` | React app |
| `sdk/`, `sdk_example.py` | generated Python SDK and an example |
| `openapitools.json` | SDK generator version |
| `setupdev.bat`, `runapplication.bat` | Windows setup and run |

## Note

Developed on macOS; the application was also run on Windows.
