const custom = params.get("custom");
const startFen = custom ? localStorage.getItem("customFen") : null;

let game = new Chess();
if (startFen) game.load(startFen);

const board = Chessboard('board', {
  draggable: true,
  position: startFen || 'start',
  onDrop: onDrop,
  onSnapEnd: () => board.position(game.fen())
});

function resetGame() {
  game = new Chess();
  board.position('start');
  updateStatus();
}