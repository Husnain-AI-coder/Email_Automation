import sqlite3
import os

def init_db():
    # Ensure data folder exists
    os.makedirs("data", exist_ok=True)

    conn = sqlite3.connect("data/sent_emails.db")
    cursor = conn.cursor()

    # Create table if not exists
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS sent_emails (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            recipient_email TEXT NOT NULL,
            recipient_name TEXT,
            company TEXT,
            subject TEXT,
            status TEXT DEFAULT 'sent',  
            sent_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()
    print("✅ Database initialized successfully.")

if __name__ == "__main__":
    init_db()