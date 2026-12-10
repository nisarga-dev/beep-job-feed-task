# Beep Job Feed Task (Backend Track)

A lightweight job-feed processing engine and REST API built for the Beep Backend Engineering assessment.

**Live Deployment:** https://beep-job-feed-task-3eux.onrender.com/jobs?city=Pune&q=analyst

## Key Features & Fixes
- **City Normalization (`normalize_city`):** Lowercases city inputs prior to `CITY_ALIASES` lookup so mixed-case entries (e.g., `Bangalore`, `BANGALORE`) resolve reliably.
- **Experience Parsing (`min_years`):** Extracts the lower bound (`nums[0]`) from experience ranges (e.g., `0-2 yrs` -> `0`) to accurately filter fresher roles.
- **Case-Insensitive Deduplication (`dedupe`):** Normalizes company, title, and city casing/whitespace to eliminate duplicate listings without altering the test suite.
- **Search & Ranking (`search`):** Filters jobs by normalized city, role keyword (`role_contains`), and fresher eligibility (`fresher_only=True`), returning deduplicated results sorted newest-first by `posted_on`.
- **REST API (`api.py`):** Exposes `GET /jobs` and `GET /health` via Flask and Gunicorn.

## API Endpoints

| Method | Endpoint | Query Parameters | Description |
| :--- | :--- | :--- | :--- |
| `GET` | `/jobs` | `city` (optional), `q` (optional) | Returns deduplicated fresher jobs matching the city and role keyword, sorted newest-first. |
| `GET` | `/health` | None | Returns `{"status": "ok"}` for deployment health checks. |

### Example Request
curl "https://beep-job-feed-task-3eux.onrender.com/jobs?city=Pune&q=analyst"
## Project Structure
- `jobfeed/feed.py` — Core normalization, deduplication, filtering, and search logic.
- `api.py` — Flask application exposing the `/jobs` and `/health` endpoints.
- `tests/test_feed.py` — Unit tests verifying normalization, experience parsing, and deduplication.
- `NOTES.md` — Concise summary of bug fixes, implementation choices, and scope trade-offs.

## Local Setup & Testing
pip install -r requirements.txt
pytest -q
python api.py
