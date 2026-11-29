# ♟️ Chess Analyzer

**Analyze your chess games. Discover your mistakes. Become a better player.**

Chess Analyzer is a full-stack chess game analysis platform that helps players understand their performance using the Stockfish chess engine.

Fetch games directly from Chess.com or upload your own PGN files to explore move-by-move analysis, engine recommendations, tactical mistakes, and detailed performance reports.

🌐 **Live Demo:** [Chess Analyzer](https://chessanalyzzer.netlify.app)

---

## ✨ Features

### ♟️ Game Import
- Fetch your latest 20 public games using a Chess.com username.
- Upload PGN files through drag-and-drop or file selection.
- Support for PGN files containing multiple games.
- Select a game to start analyzing.

### 🧠 AI-Powered Chess Analysis
- Powered by the Stockfish chess engine.
- Move-by-move position evaluation.
- Engine-recommended best moves and continuation lines.
- Identify Brilliant, Best, Excellent, Good, Inaccuracy, Mistake, and Blunder moves.
- Detect important tactical moments and sacrifices.

### 📊 Performance Reports
- Estimated player accuracy percentages.
- Average Centipawn Loss (ACPL).
- Interactive game evaluation graph.
- Critical turning points and tactical explanations.
- Personalized strategic improvement takeaways.

### 🎮 Interactive Chessboard
- Navigate through moves using keyboard controls.
- Auto-play game moves.
- Highlight important squares and moves.
- Flip the board to change orientation.
- Dynamic evaluation bar showing advantage and forced mate distances.

---

## 🛠️ Tech Stack

| Category | Technologies |
|---|---|
| Frontend | HTML, CSS, JavaScript |
| Chessboard | Chessboard.js, Chess.js |
| Charts | Chart.js |
| Backend | Python, Flask |
| Chess Engine | Stockfish |
| Chess Processing | python-chess |
| API Integration | Chess.com Public API |
| HTTP Requests | Requests |
| Deployment | Netlify, Render |
| Containerization | Docker |
| Production Server | Gunicorn |

---

## 🏗️ Architecture

Chess Analyzer uses a separated frontend and backend architecture.

- **Frontend – Netlify:** Hosts the static web application.
- **Backend – Render:** Runs the Flask API, PGN processing, and Stockfish engine.
- **Communication:** The frontend communicates with the backend through HTTP API requests.

```text
                 USER
                   |
                   v
          NETLIFY (Frontend)
                   |
             HTTP Requests
                   |
                   v
          RENDER (Backend)
                   |
             FLASK REST API
                   |
          +--------+--------+
          |                 |
          v                 v
     Chess.com API      PGN Processing
          |                 |
          +--------+--------+
                   |
                   v
            STOCKFISH ENGINE
                   |
                   v
           ANALYSIS RESULTS
                   |
                   v
           FRONTEND REPORT
```

---

## 📂 Project Structure

```text
chess-Analyzer/
│
├── frontend/
│   ├── index.html
│   ├── games.html
│   ├── analysis.html
│   ├── report.html
│   ├── about.html
│   ├── css/
│   ├── js/
│   ├── vendor/
│   └── img/
│
├── routes/
│   ├── chesscom_routes.py
│   ├── pgn_routes.py
│   └── analysis_routes.py
│
├── services/
│   ├── chesscom_service.py
│   ├── pgn_service.py
│   ├── stockfish_service.py
│   └── analysis_service.py
│
├── static/
├── templates/
├── tests/
│
├── app.py
├── config.py
├── requirements.txt
├── Dockerfile
├── render.yaml
├── netlify.toml
└── inject-env.js
```

---

## 🚀 Getting Started

Follow these steps to run Chess Analyzer locally.

### Prerequisites

- Python 3.11 or higher
- pip
- Git
- Stockfish chess engine

### 1. Clone the Repository

```bash
git clone https://github.com/amruta2007-hub/chess-Analyzer.git

cd chess-Analyzer
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it:

**Windows:**
```bash
venv\Scripts\activate
```

**macOS / Linux:**
```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Stockfish

Install Stockfish and configure its executable path using the `STOCKFISH_PATH` environment variable.

The application automatically searches standard system locations if this variable is not configured.

### 5. Start the Backend

```bash
python app.py
```

The backend will run at:

`http://127.0.0.1:5000`

Check backend health:

`http://127.0.0.1:5000/api/health`

### 6. Run the Frontend

Open another terminal from the project directory:

```bash
python -m http.server 8888 --directory frontend
```

Open:

`http://127.0.0.1:8888`

Configure the frontend API URL to point to your local backend:

`http://127.0.0.1:5000`

---

## ☁️ Deployment

Chess Analyzer uses Netlify for frontend hosting and Render for backend hosting.

### Backend Deployment – Render

1. Open [Render](https://render.com/).
2. Connect your GitHub repository.
3. Create a new Web Service.
4. Select Docker as the environment.
5. Use the repository's existing `Dockerfile`.
6. Configure the environment variables:

| Variable | Description |
|---|---|
| `SECRET_KEY` | A secure random application secret |
| `CORS_ORIGINS` | Your Netlify frontend URL |
| `STOCKFISH_DEPTH` | Engine search depth (default: 12) |
| `STOCKFISH_TIME_LIMIT` | Engine time limit in seconds (default: 0.12) |
| `STOCKFISH_THREADS` | Engine threads (default: 2) |

7. Deploy the service.
8. Verify the backend using `/api/health`.

### Frontend Deployment – Netlify

1. Open [Netlify](https://www.netlify.com/).
2. Import your GitHub repository.
3. Configure the build settings:

| Setting | Value |
|---|---|
| Base directory | Leave empty |
| Build command | `node inject-env.js` |
| Publish directory | `frontend` |

4. Add the environment variable:

| Variable | Value |
|---|---|
| `API_BASE_URL` | Your deployed Render backend URL |

5. Deploy the site.

### Configure CORS

After deployment, update the Render `CORS_ORIGINS` environment variable to your actual Netlify domain.

This allows your deployed frontend to communicate with the backend.

**Important:** Use your actual deployment URLs rather than the example URLs above.

---

## 🧪 Testing

Run the backend unit and integration tests:

```bash
python -m unittest tests/test_app.py
```

Run the cross-origin integration test:

```bash
python tests/test_cross_origin.py
```

---

## 🔌 API Health Check

The backend provides a health-check endpoint:

```http
GET /api/health
```

It returns the backend service status and Stockfish engine availability.

---

## 🎯 Project Goals

This project was built to make chess game analysis more accessible by combining chess engine evaluation with understandable performance reports.

The goal is not just to show the best move, but to help players understand **where they went wrong, why a move was inaccurate, and how they can improve.**

---

## 👩‍💻 Author

**Amruta Gaikwad**

- GitHub: [@amruta2007-hub](https://github.com/amruta2007-hub)
- Project Repository: [Chess Analyzer](https://github.com/amruta2007-hub/chess-Analyzer)
- Live Application: [Chess Analyzer](https://chessanalyzzer.netlify.app)

---

⭐ If you find this project interesting, consider giving the repository a star!