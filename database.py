"""
Database module for Tic-Tac-Toe — SQLite-backed player stats.
"""

import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tictactoe.db")


def get_connection():
    """Get a connection to the SQLite database."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """Create the players table if it doesn't exist."""
    conn = get_connection()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS players (
            id     INTEGER PRIMARY KEY AUTOINCREMENT,
            name   TEXT UNIQUE NOT NULL,
            wins   INTEGER DEFAULT 0,
            losses INTEGER DEFAULT 0,
            draws  INTEGER DEFAULT 0
        )
    """)
    conn.commit()
    conn.close()


def _ensure_player(conn, name):
    """Insert a player row if it doesn't already exist."""
    conn.execute(
        "INSERT OR IGNORE INTO players (name) VALUES (?)", (name,)
    )


def record_win(winner_name, loser_name):
    """Record a win for the winner and a loss for the loser."""
    conn = get_connection()
    _ensure_player(conn, winner_name)
    _ensure_player(conn, loser_name)
    conn.execute("UPDATE players SET wins = wins + 1 WHERE name = ?", (winner_name,))
    conn.execute("UPDATE players SET losses = losses + 1 WHERE name = ?", (loser_name,))
    conn.commit()
    conn.close()


def record_draw(player1, player2):
    """Record a draw for both players."""
    conn = get_connection()
    _ensure_player(conn, player1)
    _ensure_player(conn, player2)
    conn.execute("UPDATE players SET draws = draws + 1 WHERE name = ?", (player1,))
    conn.execute("UPDATE players SET draws = draws + 1 WHERE name = ?", (player2,))
    conn.commit()
    conn.close()


def get_all_stats():
    """Return a list of all player stats, sorted by wins descending."""
    conn = get_connection()
    rows = conn.execute(
        "SELECT name, wins, losses, draws FROM players ORDER BY wins DESC"
    ).fetchall()
    conn.close()
    return [dict(row) for row in rows]


def get_player_stats(name):
    """Return stats for a single player, or None if not found."""
    conn = get_connection()
    row = conn.execute(
        "SELECT name, wins, losses, draws FROM players WHERE name = ?", (name,)
    ).fetchone()
    conn.close()
    return dict(row) if row else None
