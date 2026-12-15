from pathlib import Path
from flask import Flask, render_template, jsonify, request
import chess

BASE_DIR = Path(__file__).resolve().parent
app = Flask(
    __name__,
    template_folder=str(BASE_DIR / "templates"),
    static_folder=str(BASE_DIR / "static"),
)

PIECE_VALUES = {
    chess.PAWN: 100, chess.KNIGHT: 320, chess.BISHOP: 330,
    chess.ROOK: 500, chess.QUEEN: 900, chess.KING: 20000
}

def evaluate(board):
    if board.is_checkmate():
        return -99999 if board.turn else 99999
    score = 0
    for sq in chess.SQUARES:
        piece = board.piece_at(sq)
        if piece:
            v = PIECE_VALUES[piece.piece_type]
            score += v if piece.color == chess.WHITE else -v
    return score

def minimax(board, depth, alpha, beta, maximizing):
    if depth == 0 or board.is_game_over():
        return evaluate(board), None
    best_move = None
    if maximizing:
        max_eval = -1e9
        for move in board.legal_moves:
            board.push(move)
            ev, _ = minimax(board, depth - 1, alpha, beta, False)
            board.pop()
            if ev > max_eval:
                max_eval, best_move = ev, move
            alpha = max(alpha, ev)
            if beta <= alpha:
                break
        return max_eval, best_move
    else:
        min_eval = 1e9
        for move in board.legal_moves:
            board.push(move)
            ev, _ = minimax(board, depth - 1, alpha, beta, True)
            board.pop()
            if ev < min_eval:
                min_eval, best_move = ev, move
            beta = min(beta, ev)
            if beta <= alpha:
                break
        return min_eval, best_move

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/game")
def game():
    return render_template("game.html")

@app.route("/four_player")
def four_player():
    return render_template("four_player.html")

@app.route("/custom_setup")
def custom_setup():
    return render_template("custom_setup.html")

@app.route("/api/bot_move", methods=["POST"])
def bot_move():
    data = request.json or {}
    fen = data["fen"]
    depth = int(data.get("depth", 3))
    board = chess.Board(fen)
    _, move = minimax(board, depth, -1e9, 1e9, board.turn == chess.WHITE)
    return jsonify({"move": move.uci() if move else None})

@app.route("/api/legal_moves", methods=["POST"])
def legal_moves():
    data = request.json or {}
    board = chess.Board(data["fen"])
    sq = chess.parse_square(data["square"])
    moves = [m.uci() for m in board.legal_moves if m.from_square == sq]
    return jsonify({"moves": moves})

if __name__ == "__main__":
    app.run(debug=True)