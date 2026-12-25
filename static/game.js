
const cells = document.querySelectorAll(".cell");
const statusText = document.getElementById("status");

async function loadGame() {
    const response = await fetch("/api/state");
    const data = await response.json();

    updateBoard(data);
}

function updateBoard(data) {
    cells.forEach((cell, index) => {
        cell.textContent = data.board[index];

        cell.disabled =
            data.board[index] !== "" || data.game_over;

        cell.style.color =
            data.board[index] === "X" ? "#38bdf8" : "#f472b6";
    });

    if (data.winner === "Draw") {
        statusText.textContent = "Match Draw!";
    }
    else if (data.winner) {
        statusText.textContent =
            "Player " + data.winner + " Wins!";
    }
    else {
        statusText.textContent =
            "Player " + data.player + "'s Turn";
    }
}

async function makeMove(position) {
    const response = await fetch("/api/move", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ position: position })
    });

    const data = await response.json();

    if (!response.ok) {
        alert(data.error);
        return;
    }

    updateBoard(data);
}

async function resetGame() {
    await fetch("/api/reset", {
        method: "POST"
    });

    loadGame();
}

loadGame();
