import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from schemas import SEORequest
from seo_analyzer import basic_seo_analysis
from openai_client import analyze_seo

app = FastAPI(title="SEO Content Analyzer")

# 🔐 CORS Configuration
# Allow localhost during development, and allow a production URL via env var.
# Example: ALLOWED_ORIGINS="https://example.com,https://www.example.com"
default_origins = [
    "http://localhost:4200",   # Angular dev
    "http://127.0.0.1:4200",
]
allowed_origins = os.getenv("ALLOWED_ORIGINS")
if allowed_origins:
    # allow comma-separated list of origins (e.g. https://example.com)
    origins = [o.strip() for o in allowed_origins.split(",") if o.strip()]
else:
    origins = default_origins

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,        # or ["*"] for testing only
    allow_credentials=True,
    allow_methods=["*"],          # GET, POST, PUT, DELETE
    allow_headers=["*"],          # Authorization, Content-Type
)

@app.post("/analyze")
def analyze_content(req: SEORequest):
    seo_metrics = basic_seo_analysis(req.content)

    prompt = f"""
    Analyze this content for SEO:
    Keyword: {req.keyword}
    Content: {req.content}

    Give:
    - SEO score (0–100)
    - Improvement suggestions
    - Optimized version
    """

    ai_result = analyze_seo(prompt)

    return {
        "metrics": seo_metrics,
        "analysis": ai_result
    }
