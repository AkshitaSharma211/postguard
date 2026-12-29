# PostGuard
A blog publishing platform that checks each post with moderation rules before it can be published.

Stack: FastAPI, SQLite, Alembic, React (Vite), Axios, OpenAPI Generator.

## Requirements
Python 3.10+ and Node.js 20.19+ or 22.12+. Java is needed only to regenerate the SDK.

## Run on Windows
    setupdev.bat
    runapplication.bat

## Run on macOS or Linux
    python3 -m venv env && source env/bin/activate
    pip install -r requirements.txt
    pip install ./sdk
    alembic upgrade head
    python main.py
In a second terminal:

    cd frontend && npm install && npm start

App: http://localhost:3000, API docs: http://localhost:8000/docs

## Sample data (optional, run once)
    python -c "import sqlite3; c = sqlite3.connect('postguard.db'); c.executescript(open('seed_data.sql').read())"

## Tests
    pytest

## Post lifecycle
draft -> approved -> published, or draft -> flagged

Any other move returns 409. A missing post returns 404 and invalid input returns 422.

## Moderation rules
- Content length of 50 to 2000 characters
- Banned words, matched as whole words
- More than 70% capital letters (when there are at least 10 letters)
- "!!!" or an aggressive phrase

All failed rules are reported together.

## Design decisions
- Short posts can be saved as drafts; length is checked on submit.
- Flagged posts cannot be resubmitted, since there is no edit endpoint.
- Published posts are read-only: no endpoint changes their content.
- Tone detection is rule-based, a simulation of an AI service.

## Python SDK
With the API running:

    npx @openapitools/openapi-generator-cli generate -i http://localhost:8000/openapi.json -g python -o sdk --package-name moderation_sdk

`--package-name` makes the expected `moderation_sdk` import work. Example: `python sdk_example.py`

## Note
Developed on macOS. The Windows scripts have not yet been tested on Windows.

## Project structure

| Path | Contents |
|---|---|
| `app/` | backend: database, model, moderation rules, routes |
| `main.py` | starts the API |
| `alembic/`, `alembic.ini` | database migrations |
| `seed_data.sql` | sample posts |
| `tests/` | rule and API tests |
| `frontend/` | React app |
| `sdk/`, `sdk_example.py` | generated Python SDK and an example |
| `openapitools.json` | SDK generator version |
| `setupdev.bat`, `runapplication.bat` | Windows setup and run |
