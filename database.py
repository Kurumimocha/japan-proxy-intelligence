import sqlite3

def initialize_database():
    conn = sqlite3.connect("proxy.db")

    conn.executescript("""
        CREATE TABLE IF NOT EXISTS companies (
            security_code TEXT PRIMARY KEY,
            company_name TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS investors (
            investor_id INTEGER PRIMARY KEY,
            investor_name TEXT UNIQUE NOT NULL
        );

        CREATE TABLE IF NOT EXISTS proposals (
            proposal_id INTEGER PRIMARY KEY,
            security_code TEXT NOT NULL,
            meeting_date TEXT NOT NULL,
            proposal_number TEXT,
            proposal_type TEXT,
            proposal_title TEXT,
            candidate_name TEXT,
            approval_rate REAL,
            source_url TEXT
        );

        CREATE TABLE IF NOT EXISTS votes (
            vote_id INTEGER PRIMARY KEY,
            proposal_id INTEGER NOT NULL,
            investor_id INTEGER NOT NULL,
            vote_result TEXT NOT NULL,
            disclosed_reason TEXT,
            estimated_reason TEXT,
            confidence REAL,
            source_url TEXT,
            UNIQUE(proposal_id, investor_id)
        );

        CREATE TABLE IF NOT EXISTS voting_policies (
            policy_id INTEGER PRIMARY KEY,
            investor_id INTEGER NOT NULL,
            effective_date TEXT,
            category TEXT,
            policy_text TEXT,
            source_url TEXT
        );
    """)

    conn.commit()
    conn.close()

    print("Database initialized successfully.")

if __name__ == "__main__":
    initialize_database()
