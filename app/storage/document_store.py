import os
import sqlite3
from datetime import datetime


class DocumentStore:

    def __init__(self, db_path="database/app.db"):

        self.db_path = db_path

        os.makedirs(
            os.path.dirname(db_path),
            exist_ok=True
        )

        self._create_tables()

    # ==================================================
    # DATABASE CONNECTION
    # ==================================================

    def _connect(self):

        return sqlite3.connect(
            self.db_path
        )

    # ==================================================
    # CREATE TABLES
    # ==================================================

    def _create_tables(self):

        with self._connect() as conn:

            cursor = conn.cursor()

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS documents (

                    id TEXT PRIMARY KEY,

                    filename TEXT NOT NULL,

                    file_path TEXT NOT NULL,

                    pages INTEGER,

                    chunks INTEGER,

                    nodes INTEGER,

                    relationships INTEGER,

                    created_at TEXT NOT NULL

                )
            """)

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS messages (

                    id INTEGER PRIMARY KEY AUTOINCREMENT,

                    role TEXT NOT NULL,

                    content TEXT NOT NULL,

                    created_at TEXT NOT NULL

                )
            """)

            conn.commit()

    # ==================================================
    # ADD DOCUMENT
    # ==================================================

    def add_document(
        self,
        document_id,
        filename,
        file_path,
        pages,
        chunks,
        nodes,
        relationships
    ):

        with self._connect() as conn:

            conn.execute(
                """
                INSERT INTO documents (

                    id,
                    filename,
                    file_path,
                    pages,
                    chunks,
                    nodes,
                    relationships,
                    created_at

                )

                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """,

                (
                    document_id,
                    filename,
                    file_path,
                    pages,
                    chunks,
                    nodes,
                    relationships,
                    datetime.now().isoformat()
                )
            )

            conn.commit()

    # ==================================================
    # GET ALL DOCUMENTS
    # ==================================================

    def get_documents(self):

        with self._connect() as conn:

            cursor = conn.cursor()

            cursor.execute("""
                SELECT
                    id,
                    filename,
                    file_path,
                    pages,
                    chunks,
                    nodes,
                    relationships,
                    created_at
                FROM documents
                ORDER BY created_at DESC
            """)

            return cursor.fetchall()

    # ==================================================
    # ADD MESSAGE
    # ==================================================

    def add_message(
        self,
        role,
        content
    ):

        with self._connect() as conn:

            conn.execute(
                """
                INSERT INTO messages (
                    role,
                    content,
                    created_at
                )

                VALUES (?, ?, ?)
                """,

                (
                    role,
                    content,
                    datetime.now().isoformat()
                )
            )

            conn.commit()

    # ==================================================
    # GET CHAT HISTORY
    # ==================================================

    def get_messages(self):

        with self._connect() as conn:

            cursor = conn.cursor()

            cursor.execute("""
                SELECT
                    role,
                    content
                FROM messages
                ORDER BY id
            """)

            return cursor.fetchall()

    # ==================================================
    # CLEAR CHAT
    # ==================================================

    def clear_messages(self):

        with self._connect() as conn:

            conn.execute(
                "DELETE FROM messages"
            )

            conn.commit()