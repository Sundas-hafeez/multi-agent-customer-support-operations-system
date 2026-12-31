"""Saves tickets and employee decisions in SQLite."""
import os
import sqlite3
from contextlib import closing
from pathlib import Path

DEFAULT_PATH = Path(__file__).resolve().parent.parent / "data" / "tickets.db"


class TicketStore:
    def __init__(self, path=None):
        self.path = path or os.getenv("TICKET_DB") or DEFAULT_PATH
        self._run("""
            CREATE TABLE IF NOT EXISTS tickets (
                ticket_id TEXT PRIMARY KEY,
                created_at TEXT, customer_message TEXT,
                category TEXT, priority TEXT, sentiment TEXT,
                status TEXT, response TEXT, draft TEXT,
                review TEXT, final_reply TEXT
            )""")

    def _run(self, query, values=()):
        with closing(sqlite3.connect(self.path)) as db:
            db.row_factory = sqlite3.Row
            with db:
                cursor = db.execute(query, values)
                return [dict(row) for row in cursor.fetchall()], cursor.rowcount

    def save(self, ticket, draft: str = ""):
        review = "not_needed" if ticket.status == "resolved" else "pending"
        self._run(
            "INSERT INTO tickets VALUES (?,?,?,?,?,?,?,?,?,?,?)",
            (
                ticket.ticket_id, ticket.created_at.isoformat(),
                ticket.customer_message, ticket.category, ticket.priority,
                ticket.sentiment, ticket.status, ticket.response, draft,
                review, "",
            ),
        )

    def get(self, ticket_id: str):
        rows, _ = self._run(
            "SELECT * FROM tickets WHERE ticket_id = ?", (ticket_id,)
        )
        return rows[0] if rows else None

    def list_all(self) -> list:
        rows, _ = self._run("SELECT * FROM tickets ORDER BY created_at DESC")
        return rows

    def approve(self, ticket_id: str, reply: str) -> bool:
        if not reply.strip():
            raise ValueError("Reply cannot be empty.")
        _, changed = self._run(
            "UPDATE tickets SET review='approved', status='resolved', "
            "final_reply=? WHERE ticket_id=? AND review='pending'",
            (reply.strip(), ticket_id),
        )
        return changed == 1

    def reject(self, ticket_id: str) -> bool:
        _, changed = self._run(
            "UPDATE tickets SET review='rejected' "
            "WHERE ticket_id=? AND review='pending'",
            (ticket_id,),
        )
        return changed == 1
