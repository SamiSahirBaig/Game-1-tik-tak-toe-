# 🎮 Tic-Tac-Toe — Web Edition

A full-stack Tic-Tac-Toe game with a stunning dark-mode UI, smart AI opponent, and persistent player stats.

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python)
![Flask](https://img.shields.io/badge/Flask-3.x-lightgrey?logo=flask)
![SQLite](https://img.shields.io/badge/Database-SQLite-green?logo=sqlite)

## ✨ Features

- **👥 Player vs Player** — Play with a friend locally
- **🤖 Player vs Computer** — Smart AI that tries to win, blocks you, and plays strategically
- **🏆 Leaderboard** — Persistent win/loss/draw stats saved per player
- **🎨 Premium UI** — Dark glassmorphism theme, gradient accents, smooth animations
- **📱 Responsive** — Works on desktop and mobile

## 🚀 Getting Started

### Prerequisites
- Python 3.10+

### Installation

```bash
# Clone the repo
git clone https://github.com/samisahirbaig/tic-tac-toe.git
cd tic-tac-toe

# Install dependencies
pip install flask

# Run the app
python app.py
```

Open **http://localhost:5000** in your browser and play! 🎉

## 📁 Project Structure

```
├── app.py              # Flask API server + game logic + AI
├── database.py         # SQLite helper for player stats
├── tic_tac_toe.py      # Standalone console version
├── templates/
│   └── index.html      # Game UI (single-page app)
└── static/
    ├── style.css       # Dark glassmorphism theme
    └── script.js       # Frontend game logic + API calls
```

## 🔌 API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Serve game UI |
| `/api/new-game` | POST | Create a new game session |
| `/api/move` | POST | Make a move (AI auto-responds in PvC) |
| `/api/stats` | GET | Get full leaderboard |

## 🛠️ Tech Stack

- **Backend:** Python, Flask
- **Frontend:** HTML, CSS, Vanilla JavaScript
- **Database:** SQLite
- **Design:** Glassmorphism, Google Fonts (Inter), CSS animations

## 📝 License

This project is open source and available under the [MIT License](LICENSE).
