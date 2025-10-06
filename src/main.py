# src/main.py
import os
import asyncio
from src.init_db import init_db
from src.agent import main as run_sales_manager  # your async main() from agent.py

def ensure_db():
    if not os.path.exists("data/sent_emails.db"):
        print("DB not found → initializing database...")
        init_db()
    else:
        print("DB exists — skipping init.")

if __name__ == "__main__":
    print("🚀 Starting ComplAI Email Automation")
    ensure_db()
    asyncio.run(run_sales_manager())
    print("✅ Done")
