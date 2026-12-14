# BhoomiNiti

> **A public-data exploration prototype for rural land-record digitisation in India.**

BhoomiNiti brings state-level land-record digitisation indicators into one interface, with an AI assistant for exploring the available dataset and an illustrative policy simulator.

## Project
- **Live application:** https://bhoominiti.vercel.app/
- **Repository:** https://github.com/Anmol29c/bhoominiti

## What the prototype does
- Displays state/UT-level land-record statistics from the bundled dataset.
- Calculates the share of villages with Computerisation of Land Records (CLR) completed.
- Ranks states by CLR percentage, village count, RoR records, and CLR-completed villages.
- Provides a map-oriented exploration interface.
- Accepts CSV imports to update or extend state-level data.
- Includes a Gemini-powered policy assistant with tools to query statistics, rank states, search resources, and run illustrative scenarios.
- Supports community-submitted resources with pending/verified status.

## Data scope and limitations

The bundled seed dataset is documented as based on **Lok Sabha Unstarred Question 749, dated 25 July 2023 (Annexure 1)**.

- The seed data is a dated snapshot, not a live government feed.
- The application does not contain district-level or land-dispute data unless separately imported.
- CSV imports can add or update state-level values; validate source files before importing.
- The policy simulator is illustrative and is not a forecast or an evaluation of actual policy outcomes.
- AI-generated explanations should be checked against the underlying data and cited resources.

## How it works

```text
Seed dataset / CSV import
          |
          v
State-level statistics
          |
     +----+----------------+
     |                     |
     v                     v
Dashboard & ranking    Gemini assistant
     |                     |
     v                     v
Map exploration       Data / resource tools
     |                     |
     +----------+----------+
                |
                v
       Illustrative simulator
```

## Technology

| Layer | Technology |
|---|---|
| API | Python, FastAPI |
| Validation | Pydantic |
| Data | JSON seed/store files, CSV import |
| AI assistant | Google Gemini (google-genai) |
| Frontend | Static web assets served by FastAPI |
| Deployment | Python hosting; Vercel URL listed for the app |

## Run locally

### 1. Clone and install

```bash
git clone https://github.com/Anmol29c/bhoominiti.git
cd bhoominiti
python -m venv .venv
```

Activate the environment, then install dependencies:

```bash
# Windows
.venv\\Scripts\\activate

# macOS / Linux
source .venv/bin/activate

pip install -r requirements.txt
```

### 2. Configure environment

Set GEMINI_API_KEY in your shell or deployment environment.

Optional settings:
- GEMINI_MODEL — model name; defaults to gemini-2.5-flash.
- ADMIN_KEY — protects resource approval when configured. Keep it private.

### 3. Start the API

```bash
uvicorn app:app --reload
```

Open http://127.0.0.1:8000 in your browser.

## API overview

| Endpoint | Purpose |
|---|---|
| GET /api/data | Read the current dataset |
| POST /api/resources | Submit a resource for review |
| POST /api/resources/{id}/approve | Approve a resource (admin key when configured) |
| POST /api/import | Import state-level CSV data |
| POST /api/chat | Ask the Gemini-powered assistant |

## CSV import format

The importer accepts columns equivalent to:

```csv
state,total_ror,total_villages,clr_villages
Example State,100000,5000,3200
```

The importer also recognizes common column-name variants. Review the source and units before importing; imported values update the stored dataset.

## Engineering notes

This project explores data-backed APIs, derived indicators from tabular public data, tool-using LLM workflows grounded in application data, CSV ingestion, and JSON persistence.

## Roadmap
- [ ] Add automated tests for calculations and CSV edge cases.
- [ ] Add dataset provenance and update timestamps in the UI.
- [ ] Add schema validation and import preview before applying changes.
- [ ] Replace local JSON persistence with a managed database for production.
- [ ] Add stronger authentication and role-based resource moderation.
- [ ] Add automated data-quality checks.

## Author

**Anmol Chaturvedi**  
B.Tech Computer Science & Engineering

- GitHub: https://github.com/Anmol29c
- LinkedIn: https://www.linkedin.com/in/anmol-chaturvedi-a911b5413/

---

**BhoomiNiti is a prototype for public-data exploration, not an official government service.**


## Operational safeguards

- CSV imports are limited to 5 MB and must be UTF-8 encoded.
- Resource approval is disabled unless `ADMIN_KEY` is configured on the server.
  Approval requests must send that secret in the `X-Admin-Key` header.
- Keep `ADMIN_KEY` in the hosting provider's secret environment settings; never
  commit it or expose it in browser-side JavaScript.
- The JSON store is suitable for a small prototype only. Use a managed database
  with backups and access controls before handling important or sensitive records.
