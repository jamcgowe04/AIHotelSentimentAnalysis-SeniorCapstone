import os
import sqlite3
import json
from datetime import datetime, timezone
from contextlib import closing


BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATABASE_PATH = os.getenv(
    "DATABASE_PATH",
    os.path.join(BASE_DIR, "data", "stayinsight.db")
)



def get_connection():

    os.makedirs(
        os.path.dirname(os.path.abspath(DATABASE_PATH)),
        exist_ok=True
    )

    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row

    return connection


def init_db():

    with closing(get_connection()) as connection:

        connection.execute("""
            CREATE TABLE IF NOT EXISTS analyses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                filename TEXT NOT NULL,
                analyzed_at TEXT NOT NULL,
                total_reviews INTEGER NOT NULL,
                results_json TEXT NOT NULL
            )
        """)

        connection.commit()



def save_analysis(filename, total_reviews, results):

    with closing(get_connection()) as connection:

        cursor = connection.execute("""
            INSERT INTO analyses (
                filename,
                analyzed_at,
                total_reviews,
                results_json
            )
            VALUES (?, ?, ?, ?)
        """, (
            filename,
            datetime.now(timezone.utc).isoformat(),
            total_reviews,
            json.dumps(results, allow_nan=False)
        ))

        connection.commit()

        return cursor.lastrowid

    
def get_all_analyses():

    with closing(get_connection()) as connection:

        rows = connection.execute("""
            SELECT *
            FROM analyses
            ORDER BY id DESC
        """).fetchall()

        analyses = []

        for row in rows:
            analysis = dict(row)
            analysis["results"] = json.loads(
                analysis.pop("results_json")
            )

            analyses.append(analysis)

        return analyses



def get_analysis(analysis_id):

    with closing(get_connection()) as connection:

        row = connection.execute("""
            SELECT *
            FROM analyses
            WHERE id = ?
        """, (analysis_id,)).fetchone()

        if row is None:
            return None

        analysis = dict(row)
        analysis["results"] = json.loads(
            analysis.pop("results_json")
        )

        return analysis