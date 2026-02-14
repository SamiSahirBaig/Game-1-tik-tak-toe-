/* ═══════════════════════════════════════════════════════════════
   Tic-Tac-Toe — Frontend Logic
   ═══════════════════════════════════════════════════════════════ */

// ─── State ───────────────────────────────────────────────────
let gameId = null;
let currentMode = null;
let playerX = "";
let playerO = "";
let currentTurn = "X";
let gameOver = false;

// ─── DOM Elements ────────────────────────────────────────────
const screenMenu = document.getElementById("screen-menu");
const screenGame = document.getElementById("screen-game");
const nameInputs = document.getElementById("name-inputs");
const playerOGroup = document.getElementById("player-o-group");
const inputPlayerX = document.getElementById("input-player-x");
const inputPlayerO = document.getElementById("input-player-o");
const cells = document.querySelectorAll(".cell");
const turnText = document.getElementById("turn-text");
const labelX = document.getElementById("label-x");
const labelO = document.getElementById("label-o");
const badgeX = document.getElementById("info-player-x");
const badgeO = document.getElementById("info-player-o");
const resultOverlay = document.getElementById("result-overlay");
const resultText = document.getElementById("result-text");
const leaderboardMenu = document.getElementById("leaderboard-menu");
const btnPvp = document.getElementById("btn-pvp");
const btnPvc = document.getElementById("btn-pvc");

// ─── Particles Background ───────────────────────────────────
(function initParticles() {
    const container = document.getElementById("particles");
    for (let i = 0; i < 15; i++) {
        const span = document.createElement("span");
        const size = Math.random() * 120 + 40;
        span.style.width = size + "px";
        span.style.height = size + "px";
        span.style.left = Math.random() * 100 + "%";
        span.style.top = Math.random() * 100 + "%";
        span.style.animationDelay = Math.random() * 10 + "s";
        span.style.animationDuration = (Math.random() * 10 + 10) + "s";
        container.appendChild(span);
    }
})();

// ─── Load leaderboard on page load ──────────────────────────
loadLeaderboard();

// ─── Mode Selection ─────────────────────────────────────────
function selectMode(mode) {
    currentMode = mode;
    btnPvp.classList.toggle("selected", mode === "pvp");
    btnPvc.classList.toggle("selected", mode === "pvc");

    nameInputs.style.display = "block";
    nameInputs.scrollIntoView({ behavior: "smooth" });

    if (mode === "pvc") {
        playerOGroup.style.display = "none";
        inputPlayerO.value = "";
    } else {
        playerOGroup.style.display = "block";
    }

    inputPlayerX.focus();
}

// ─── Start Game ─────────────────────────────────────────────
async function startGame() {
    if (!currentMode) return;

    playerX = inputPlayerX.value.trim() || "Player 1";
    playerO = currentMode === "pvc" ? "Computer" : (inputPlayerO.value.trim() || "Player 2");

    try {
        const res = await fetch("/api/new-game", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
                player_x: playerX,
                player_o: playerO,
                mode: currentMode,
            }),
        });
        const data = await res.json();
        gameId = data.game_id;
        currentTurn = "X";
        gameOver = false;

        // Update labels
        labelX.textContent = playerX;
        labelO.textContent = playerO;

        // Clear board
        cells.forEach(cell => {
            cell.textContent = "";
            cell.className = "cell";
        });

        // Switch screen
        showScreen("game");
        updateTurnUI();
    } catch (err) {
        console.error("Failed to start game:", err);
    }
}

// ─── Make Move ──────────────────────────────────────────────
async function makeMove(position) {
    if (gameOver) return;

    const cell = cells[position];
    if (cell.classList.contains("taken")) return;

    // Prevent clicks during AI turn
    if (currentMode === "pvc" && currentTurn === "O") return;

    try {
        const res = await fetch("/api/move", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ game_id: gameId, position: position }),
        });
        const data = await res.json();

        if (data.error) {
            console.warn(data.error);
            return;
        }

        // Update board from server response
        updateBoard(data.board);

        // If AI made a move, highlight it
        if (data.ai_position !== undefined && data.ai_position >= 0) {
            const aiCell = cells[data.ai_position];
            aiCell.classList.add("just-placed");
        }

        if (data.game_over) {
            gameOver = true;
            showResult(data.winner);
        } else {
            currentTurn = data.current;
            updateTurnUI();
        }
    } catch (err) {
        console.error("Move failed:", err);
    }
}

// ─── Update Board ───────────────────────────────────────────
function updateBoard(board) {
    board.forEach((val, i) => {
        const cell = cells[i];
        const wasEmpty = !cell.classList.contains("taken");

        if (val === "X") {
            cell.textContent = "✕";
            cell.classList.add("taken", "x-cell");
            if (wasEmpty) cell.classList.add("just-placed");
        } else if (val === "O") {
            cell.textContent = "○";
            cell.classList.add("taken", "o-cell");
            if (wasEmpty) cell.classList.add("just-placed");
        }
    });

    // Remove animation class after it plays
    setTimeout(() => {
        cells.forEach(c => c.classList.remove("just-placed"));
    }, 400);
}

// ─── Turn Indicator ─────────────────────────────────────────
function updateTurnUI() {
    const name = currentTurn === "X" ? playerX : playerO;
    turnText.textContent = `${name}'s turn`;

    badgeX.classList.toggle("active-turn", currentTurn === "X");
    badgeO.classList.toggle("active-turn", currentTurn === "O");
}

// ─── Show Result ────────────────────────────────────────────
const WIN_COMBOS = [
    [0,1,2],[3,4,5],[6,7,8],
    [0,3,6],[1,4,7],[2,5,8],
    [0,4,8],[2,4,6],
];

function showResult(winner) {
    // Highlight winning cells
    if (winner !== "Draw") {
        for (const [a,b,c] of WIN_COMBOS) {
            if (cells[a].textContent && cells[a].textContent === cells[b].textContent && cells[b].textContent === cells[c].textContent) {
                cells[a].classList.add("win-cell");
                cells[b].classList.add("win-cell");
                cells[c].classList.add("win-cell");
                break;
            }
        }
    }

    setTimeout(() => {
        if (winner === "Draw") {
            resultText.textContent = "🤝 It's a Draw!";
            resultText.className = "draw-text";
        } else {
            const name = winner === "X" ? playerX : playerO;
            resultText.textContent = `🏆 ${name} Wins!`;
            resultText.className = "";
        }
        resultOverlay.style.display = "flex";
    }, 600);
}

// ─── Play Again ─────────────────────────────────────────────
async function playAgain() {
    resultOverlay.style.display = "none";
    await startGame();
}

// ─── Back to Menu ───────────────────────────────────────────
function backToMenu() {
    resultOverlay.style.display = "none";
    showScreen("menu");
    loadLeaderboard();
}

// ─── Screen Switcher ────────────────────────────────────────
function showScreen(name) {
    screenMenu.classList.toggle("active", name === "menu");
    screenGame.classList.toggle("active", name === "game");
}

// ─── Leaderboard ────────────────────────────────────────────
async function loadLeaderboard() {
    try {
        const res = await fetch("/api/stats");
        const stats = await res.json();

        if (!stats.length) {
            leaderboardMenu.innerHTML = '<p class="muted">No games played yet.</p>';
            return;
        }

        let html = `
            <table class="lb-table">
                <thead>
                    <tr>
                        <th>#</th>
                        <th>Player</th>
                        <th>W</th>
                        <th>L</th>
                        <th>D</th>
                    </tr>
                </thead>
                <tbody>
        `;

        stats.forEach((p, i) => {
            const medals = ["🥇", "🥈", "🥉"];
            const rank = i < 3 ? medals[i] : (i + 1);
            html += `
                <tr>
                    <td class="rank">${rank}</td>
                    <td class="name-col">${escapeHtml(p.name)}</td>
                    <td class="win-col">${p.wins}</td>
                    <td class="loss-col">${p.losses}</td>
                    <td class="draw-col">${p.draws}</td>
                </tr>
            `;
        });

        html += "</tbody></table>";
        leaderboardMenu.innerHTML = html;
    } catch (err) {
        console.error("Failed to load leaderboard:", err);
    }
}

// ─── Utility ────────────────────────────────────────────────
function escapeHtml(str) {
    const div = document.createElement("div");
    div.textContent = str;
    return div.innerHTML;
}
