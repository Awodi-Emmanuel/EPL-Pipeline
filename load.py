import sqlite3

def load_data(data, db_name="database.db"):
    """
    Load transformed data into a local SQLite database.
    
    Args:
        data (list): Transformed post data.
        db_name (str): Name of SQLite database file.
    """
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()

    # Create table if not exists
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS posts (
            userId INTEGER,
            id INTEGER PRIMARY KEY,
            title TEXT,
            body TEXT
        )
    """)

    # Insert data into table
    for post in data:
        cursor.execute("""
            INSERT OR REPLACE INTO posts (userId, id, title, body)
            VALUES (?, ?, ?, ?)
        """, (post["userId"], post["id"], post["title"], post["body"]))

    conn.commit()
    conn.close()
