"""
Flask backend for Tic-Tac-Toe web application.
"""

import random
from flask import Flask, request, jsonify, render_template

import database

app = Flask(__name__)

# ─── In-memory game state (per-session, single game at a time) ──
games = {}


def new_game_state(player_x, player_o, mode):
    """Create a fresh game state dict."""
    return {
        "board": [""] * 9,
        "current": "X",
        "player_x": player_x,
        "player_o": player_o,
        "mode": mode,        # "pvp" or "pvc"
        "winner": None,
        "game_over": False,
    }


def check_winner(board):
    """Return 'X', 'O', 'Draw', or None."""
    combos = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6),
    ]
    for a, b, c in combos:
        if board[a] and board[a] == board[b] == board[c]:
            return board[a]
    if "" not in board:
        return "Draw"
    return None


def ai_move(board):
    """Simple AI: win > block > center > corner > random."""
    # Try to win
    for i in range(9):
        if board[i] == "":
            board[i] = "O"
            if check_winner(board) == "O":
                board[i] = ""
                return i
            board[i] = ""
    # Block opponent
    for i in range(9):
        if board[i] == "":
            board[i] = "X"
            if check_winner(board) == "X":
                board[i] = ""
                return i
            board[i] = ""
    # Center
    if board[4] == "":
        return 4
    # Corners
    corners = [0, 2, 6, 8]
    random.shuffle(corners)
    for c in corners:
        if board[c] == "":
            return c
    # Any
    available = [i for i in range(9) if board[i] == ""]
    return random.choice(available) if available else -1


# ─── Routes ─────────────────────────────────────────────────────

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/new-game", methods=["POST"])
def api_new_game():
    data = request.json
    player_x = data.get("player_x", "Player 1").strip() or "Player 1"
    player_o = data.get("player_o", "Player 2").strip() or "Player 2"
    mode = data.get("mode", "pvp")

    if mode == "pvc":
        player_o = "Computer"

    game_id = str(random.randint(100000, 999999))
    games[game_id] = new_game_state(player_x, player_o, mode)

    return jsonify({
        "game_id": game_id,
        "board": games[game_id]["board"],
        "current": "X",
        "player_x": player_x,
        "player_o": player_o,
        "mode": mode,
    })


@app.route("/api/move", methods=["POST"])
def api_move():
    data = request.json
    game_id = data.get("game_id")
    position = data.get("position")

    if game_id not in games:
        return jsonify({"error": "Game not found"}), 404

    game = games[game_id]

    if game["game_over"]:
        return jsonify({"error": "Game is already over"}), 400

    if position < 0 or position > 8 or game["board"][position] != "":
        return jsonify({"error": "Invalid move"}), 400

    # Place the piece
    game["board"][position] = game["current"]
    result = check_winner(game["board"])

    if result:
        game["game_over"] = True
        game["winner"] = result
        _record_result(game)
        return jsonify({
            "board": game["board"],
            "current": game["current"],
            "winner": result,
            "game_over": True,
        })

    # Switch turns
    game["current"] = "O" if game["current"] == "X" else "X"

    response = {
        "board": game["board"],
        "current": game["current"],
        "winner": None,
        "game_over": False,
    }

    # If PvC and it's O's turn, auto-play AI
    if game["mode"] == "pvc" and game["current"] == "O":
        ai_pos = ai_move(game["board"])
        if ai_pos >= 0:
            game["board"][ai_pos] = "O"
            result = check_winner(game["board"])
            if result:
                game["game_over"] = True
                game["winner"] = result
                _record_result(game)
                return jsonify({
                    "board": game["board"],
                    "current": "O",
                    "winner": result,
                    "game_over": True,
                    "ai_position": ai_pos,
                })
            game["current"] = "X"
            response = {
                "board": game["board"],
                "current": "X",
                "winner": None,
                "game_over": False,
                "ai_position": ai_pos,
            }

    return jsonify(response)


@app.route("/api/stats", methods=["GET"])
def api_stats():
    stats = database.get_all_stats()
    return jsonify(stats)


@app.route("/api/stats/<name>", methods=["GET"])
def api_player_stats(name):
    stats = database.get_player_stats(name)
    if stats is None:
        return jsonify({"error": "Player not found"}), 404
    return jsonify(stats)


def _record_result(game):
    """Persist the game result to the database."""
    px = game["player_x"]
    po = game["player_o"]
    winner = game["winner"]

    if winner == "Draw":
        database.record_draw(px, po)
    elif winner == "X":
        database.record_win(px, po)
    elif winner == "O":
        database.record_win(po, px)


# ─── Entry point ────────────────────────────────────────────────

if __name__ == "__main__":
    database.init_db()
    print("\n  🎮 Tic-Tac-Toe server running at http://localhost:5000\n")
    app.run(debug=True, port=5000)
