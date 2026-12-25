
from flask import Flask, render_template, request, jsonify
import os

app = Flask(__name__)

board = [""] * 9
current_player = "X"
game_over = False
winner = None

winning_combinations = [
    [0, 1, 2],
    [3, 4, 5],
    [6, 7, 8],
    [0, 3, 6],
    [1, 4, 7],
    [2, 5, 8],
    [0, 4, 8],
    [2, 4, 6]
]


def check_winner():
    for combo in winning_combinations:
        a, b, c = combo

        if board[a] and board[a] == board[b] == board[c]:
            return board[a]

    return None


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/state")
def get_state():
    return jsonify({
        "board": board,
        "player": current_player,
        "winner": winner,
        "game_over": game_over
    })


@app.route("/api/move", methods=["POST"])
def make_move():
    global current_player, game_over, winner

    if game_over:
        return jsonify({"error": "Game is over"}), 400

    data = request.get_json()

    try:
        position = int(data["position"])
    except (KeyError, TypeError, ValueError):
        return jsonify({"error": "Invalid position"}), 400

    if not 0 <= position < 9:
        return jsonify({"error": "Invalid position"}), 400

    if board[position] != "":
        return jsonify({"error": "Already occupied"}), 400

    board[position] = current_player

    winner = check_winner()

    if winner:
        game_over = True

    elif "" not in board:
        game_over = True
        winner = "Draw"

    else:
        current_player = "O" if current_player == "X" else "X"

    return jsonify({
        "board": board,
        "player": current_player,
        "winner": winner,
        "game_over": game_over
    })


@app.route("/api/reset", methods=["POST"])
def reset_game():
    global board, current_player, game_over, winner

    board = [""] * 9
    current_player = "X"
    game_over = False
    winner = None

    return jsonify({"success": True})


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000))
    )
