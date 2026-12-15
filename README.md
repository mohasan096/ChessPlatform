Here is a complete, professional `README.md` file tailored to your project. You can save this as **`README.md`** in the root folder of your project (and push it to GitHub for Render).

---

# ⚔️ Chess Platform

A multi-mode web-based Chess Platform built with **Python (Flask)**, **Stockfish AI**, and **Vanilla JavaScript**. It supports standard 2-player chess, AI matches with adjustable difficulty, a 12×12 four-player variant, and a two-half custom board editor.

Created by **Mohammad Hasan Bin Abedin** (BUET ChE-24) • [mohasan096.netlify.app](https://mohasan096.netlify.app)

---

## ✨ Features & Game Modes

### 👥 1. 2 Player Chess (Local PvP)
* Play against a friend on the same device.
* Drag-and-drop piece movement powered by `chessboard.js` and `chess.js`.
* Automatic pawn promotion to Queens.
* Checkmate and draw detection.

### 🤖 2. Player vs Bot (Stockfish AI)
* Challenge the **Stockfish** chess engine running on the Python backend.
* Adjustable difficulty levels:
  * **Easy:** Depth 2
  * **Medium:** Depth 3 (Default)
  * **Hard:** Depth 4
* Asynchronous move calculation via `/api/bot_move`.

### 🎯 3. 4 Player Chess (12×12 Board)
* Free-for-all match for 4 players on a **12×12 board**: Red, Blue, Yellow, and Green.
* Turn order: `Red → Blue → Yellow → Green`.
* Custom directional pawn movement, two-step initial pawn moves, captures, and sliding piece path checking.
* Click-to-select and click-to-move interface with highlighted selected squares.

### 🛠️ 4. Two-Half Custom Setup
* **Black** configures the top half (ranks 8–5) and **White** configures the bottom half (ranks 4–1).
* Piece palette for Pawn, Knight, Bishop, Rook, Queen, and King.
* Per-half controls:
  * **Standard Half** (reset to standard layout)
  * **Randomize Half** (randomized pieces with guaranteed King)
  * **Clear Half**
  * **Lock / Unlock Half** (prevents accidental edits; right-click to remove pieces when unlocked)
* Validates custom positions using FEN before starting (requires exactly one King per side, no pawns on 1st/8th ranks, and no illegal pre-move check).
* Supports starting against another player or the Stockfish Bot.

---

## 🛠️ Tech Stack

* **Backend:** Python, Flask, Stockfish
* **Frontend:** HTML5, CSS3, Vanilla JavaScript
* **Libraries (CDN):**
  * [chess.js](https://cdnjs.cloudflare.com/ajax/libs/chess.js/0.10.3/chess.min.js) (v0.10.3)
  * [chessboard.js](https://unpkg.com/@chrisoakman/chessboardjs@1.0.0/dist/chessboard-1.0.0.min.js) (v1.0.0)
  * [jQuery](https://code.jquery.com/jquery-3.6.0.min.js) (v3.6.0)
* **Deployment:** Docker / Render / Hugging Face Spaces (requires Linux Stockfish binary)

---

## 📂 Project Structure

```text
chess/
├── Backend.py              # Main Flask application & routes
├── Stfish.py               # Stockfish engine integration
├── Run.bash                # Startup script
├── requirements.txt        # Python dependencies
├── Dockerfile              # Docker configuration for Stockfish + Flask
├── static/
│   └── css/
│       └── style.css       # Main stylesheet
└── templates/
    ├── index.html          # Lobby / Mode selection
    ├── game.html           # 2-Player & Bot game view
    ├── four_player.html    # 12x12 4-Player chess
    └── custom_setup.html   # Two-half custom board editor
```

---

## 🚀 Local Setup

### Prerequisites
* Python 3.9+
* Stockfish installed locally

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/your-username/chess-platform.git
   cd chess-platform
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv venv
   # Windows:
   venv\Scripts\activate
   # Linux/macOS:
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure Stockfish Path:**
   In `Stfish.py`, ensure the Stockfish path points to your local executable:
   * **Windows:** `C:/path/to/stockfish.exe`
   * **Linux:** `/usr/games/stockfish`

5. **Run the Flask app:**
   ```bash
   python Backend.py
   ```
   Open `http://127.0.0.1:5000/` in your browser.

---

## ☁️ Deployment (Free Hosting with Stockfish)

Because the AI mode uses **Stockfish**, Netlify/Vercel static hosting will not work (Stockfish requires a Python server and Linux binary). Deploy using **Render** with Docker:

1. Push your project to GitHub.
2. Create a `Dockerfile` in the root directory:
   ```dockerfile
   FROM python:3.9-slim

   RUN apt-get update && apt-get install -y stockfish

   WORKDIR /app
   COPY . .
   RUN pip install -r requirements.txt

   EXPOSE 10000
   CMD ["python", "Backend.py"]
   ```
3. Ensure `Stfish.py` uses `/usr/games/stockfish` as the path.
4. On [Render.com](https://render.com), create a **New Web Service**, connect your repo, select **Docker** runtime, and choose the **Free** plan.

---

## 🔌 API Endpoints

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/` | Lobby page |
| `GET` | `/game?mode=pvp\|bot&custom=1` | Standard 2-player or Bot game page |
| `GET` | `/four_player` | 4-Player 12×12 chess page |
| `GET` | `/custom_setup` | Two-half custom board setup page |
| `POST` | `/api/bot_move` | Accepts `{ fen, depth }` and returns `{ move }` from Stockfish |

---

## 👤 Author

**Mohammad Hasan Bin Abedin**  
BUET ChE-24  
🌐 [mohasan096.netlify.app](https://mohasan096.netlify.app)
