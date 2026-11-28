"""Vercel serverless entry point for anime-sync-api."""
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
os.environ.setdefault("DATABASE_URL", "sqlite+aiosqlite:////tmp/anime.db")

from mangum import Mangum  # noqa: E402
from app.main import app  # noqa: E402

handler = Mangum(app)
