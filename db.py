import sqlite3
import json

DB_FILE = "chat_history.db"

def init_db():
    """Initialize the SQLite database for chat history."""
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS sessions (
            session_id TEXT PRIMARY KEY,
            history_json TEXT
        )
    ''')
    conn.commit()
    conn.close()

def save_chat_history(session_id, chat_history):
    """Save the chat history JSON string to the database."""
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    history_str = json.dumps(chat_history)
    cursor.execute('''
        INSERT INTO sessions (session_id, history_json)
        VALUES (?, ?)
        ON CONFLICT(session_id) DO UPDATE SET history_json=excluded.history_json
    ''', (session_id, history_str))
    conn.commit()
    conn.close()

def load_chat_history(session_id):
    """Load the chat history from the database."""
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute('SELECT history_json FROM sessions WHERE session_id = ?', (session_id,))
    row = cursor.fetchone()
    conn.close()
    
    if row and row[0]:
        try:
            return json.loads(row[0])
        except json.JSONDecodeError:
            return []
    return []

# Initialize the db when the module loads
init_db()
