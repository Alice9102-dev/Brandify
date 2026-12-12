# Brandify

Market intelligence for clothing brands: track prices, compare competitors, read customer sentiment and monitor brand news in one dashboard.

## The problem

Brands need to know what competitors charge, what customers complain about and what is being said about them. That information is scattered across store pages, review files and news sites. Brandify brings it together.

## Features

| Feature | What it does |
|---|---|
| Price collection | Collects product prices through Olostep or public store product feeds |
| Price tracking | Detects price changes and charts each product's history |
| Category price ranges | Shows lowest, median and highest collected price per store |
| Retailer comparison | Matches the same product name and size across stores |
| Competitor workspace | Links competitor businesses and finds similar products |
| Review analysis | Scores sentiment, extracts aspects and groups complaints from a CSV |
| Brand monitoring | Searches recent web mentions and flags risk terms |
| Advisor | Answers questions about the stored data using Groq |
| MCP server | Exposes prices, reviews and reports as tools for AI assistants |

## Tech stack

- Backend: Python, FastAPI, SQLAlchemy, SQLite
- Frontend: HTML, CSS and vanilla JavaScript
- NLP: RoBERTa sentiment model, sentence-transformers, scikit-learn
- Services: Olostep (web data), Groq (language model)

## How it works

```
Store pages and feeds ─┐
Review CSV files ──────┼─> collectors and processors ─> SQLite ─> services ─> API ─┬─> Dashboard
News and web mentions ─┘                                                           └─> Advisor (Groq)
```

The MCP server calls the same services directly.

## Getting started

You need Python (developed on 3.14), an [Olostep](https://www.olostep.com) API key for collection and a [Groq](https://groq.com) API key for the advisor.

Windows (PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
notepad .env
python -m uvicorn main:app --reload
```

macOS / Linux

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env    # then add your keys
uvicorn main:app --reload
```

Open <http://localhost:8000>. Interactive API docs are at <http://localhost:8000/docs>. Run all commands from the project folder. The sentiment and clustering models download on first use.

## Configuration

Set these in `.env`. Never commit that file.

| Variable | Purpose |
|---|---|
| `OLOSTEP_API_KEY` | Required for Olostep collection and brand monitoring |
| `GROQ_API_KEY` | Required for the advisor |
| `GROQ_MODEL` | Optional model override |
| `DATABASE_URL` | Optional; defaults to `brandify.db` |
| `BRANDIFY_SEARCH_QUERY` | Optional default product search |
| `OLOSTEP_STRUCTURED` | Set to `1` for structured extraction by default |
| `OLOSTEP_PARSER_ID` | Optional custom Olostep parser |
| `OLOSTEP_WAIT_MS` | Optional page wait time for structured extraction |

## Collecting data

```bash
python -m scripts.collect_clothing                    # public store feeds, no Olostep credits
python -m scripts.collect_competitors                 # Olostep, asks before spending credits
python -m scripts.collect_competitors Khaadi Sapphire # chosen businesses
```

## Demo mode

Stores rarely sell identically named products, so the demo adds **simulated** listings to show exact matching and price alerts. They are labelled in the price comparison and history views, and are not real store prices.

```bash
python -m demo.seed_price_demo            # add simulated listings
python -m demo.simulate_drop              # 10% drop on one demo product (also seeds)
python -m demo.simulate_drop --undo       # undo the drop
python -m demo.seed_price_demo --remove   # remove all demo listings
```

To demo review analysis, upload `data/sample_reviews.csv` (simulated reviews).

### Suggested walkthrough

1. Select a business and link a competitor.
2. Review category price ranges and similar products.
3. Open a product's price history.
4. Upload the sample reviews and show the complaint themes.
5. Ask the advisor a question about the data.

## Main API endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/prices/collect` | Collect prices |
| GET | `/prices/products` | Latest stored prices |
| GET | `/prices/changes` | Detected price changes |
| GET | `/prices/history/{product_id}` | Price history |
| GET | `/prices/categories` | Category price ranges |
| GET | `/prices/compare` | Same-product comparison |
| GET | `/competitors/compare/{business_id}` | Similar competitor products |
| POST | `/reviews/upload` | Upload a review CSV |
| POST | `/brand/monitor?brand=` | Search brand mentions |
| POST | `/ask` | Ask the advisor |
| GET | `/reports/daily` | Combined report |
| GET | `/health` | Health check |

## Project structure

```
api/          HTTP routes
services/     business logic
collectors/   web data collection
processors/   sentiment and clustering
database/     models and connection
static/       dashboard
mcp_server/   MCP tools
scripts/      data collection commands
demo/         simulated demo scripts
data/         sample reviews
tests/        logic and MCP checks
main.py       application entry point
```

## Tests

```bash
python -m tests.logic_tests
python -m tests.test_mcp
```

## Limitations

- There is no login or rate limiting. Run it locally and do not expose it to the internet.
- Collection depends on page layout; pages without a verifiable product and price are skipped.
- Saved prices are snapshots from their collection date, not a live feed.
- "Similar products" are estimated matches, not identical items.

## Roadmap

- Authentication and rate limiting
- Direct product link collection
- Scheduled collection with price alerts
