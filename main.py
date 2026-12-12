import os

from dotenv import load_dotenv

# Drop unfilled placeholder keys so the values in .env can take effect.
for _name in ("GROQ_API_KEY", "OLOSTEP_API_KEY"):
    if os.environ.get(_name, "").startswith("PASTE"):
        del os.environ[_name]
load_dotenv(encoding="utf-8-sig")

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from api import (advisor_routes, brand_monitor_routes, brand_routes,
                 competitor_routes, price_routes, review_routes)
from services.competitor_service import seed_directory

app = FastAPI(title="Brandify API")
app.add_middleware(CORSMiddleware, allow_methods=["*"], allow_headers=["*"],
                   allow_origins=["http://localhost:5173", "http://localhost:3000"])

for module in (price_routes, review_routes, advisor_routes,
               brand_monitor_routes, brand_routes, competitor_routes):
    app.include_router(module.router)

app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/health")
def health():
    return {"status": "ok", "service": "brandify-backend"}


@app.get("/")
def dashboard():
    return FileResponse("static/index.html")


seed_directory()
