document.addEventListener("DOMContentLoaded", () => {
    const boardEl = document.getElementById("board");
    if (!boardEl) return;

    const gameId = boardEl.dataset.gameId;

    boardEl.addEventListener("click", async (e) => {
        const cell = e.target.closest(".cell");
        if (!cell) return;

        const index = cell.dataset.index;
        const player = document.getElementById("turn")?.textContent;

        let res = await fetch("/api/move/", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ game_id: gameId, index, player })
        });

        let data = await res.json();

        if (!data.success) {
            alert(data.message);
            return;
        }

        // Update board
        document.querySelectorAll(".cell").forEach((c, i) => {
            c.textContent = data.board[i] === "-" ? "" : data.board[i];
        });

        if (data.winner) {
            document.getElementById("status").innerHTML =
                data.winner === "D" ? "Draw!" : "Winner: " + data.winner;
        } else {
            document.getElementById("turn").textContent = data.current_turn;
        }
    });
});
