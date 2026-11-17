import { grid, writeMap, REPO } from './mapkit.mjs';
const root = REPO;
const B = 976;
const W = 30, H = 20;
// x: 0 L, 1 l, 2-9 graphics desk, 10 wall (opening at y 5-6), 11-27 newsroom, 28 r (exit at y 5-6), 29 R
// y: 1 wall face, 2-8 graphics desk / newsroom, 9-10 wall (openings at x 6-7 to the archive, x 14-15 to the
//    editor's office, x 24-25 to the print room), 11-18 archive (x 2-10), office (x 12-17), print room (x 19-27)
const rows = Array.from({ length: H }, () => Array(W).fill('.'));
const put = (x, y, c) => { rows[y][x] = c; };
const fill = (x0, y0, x1, y1, c) => { for (let y = y0; y <= y1; y++) for (let x = x0; x <= x1; x++) put(x, y, c); };
fill(0, 0, W - 1, 0, '#');
fill(0, 19, W - 1, 19, '#');
for (let y = 1; y <= 18; y++) { put(0, y, 'L'); put(1, y, 'l'); put(28, y, 'r'); put(29, y, 'R'); }
put(1, 1, '#'); put(28, 1, '#'); put(1, 18, 'l');
fill(2, 1, 27, 1, '=');
// the wall between the upper and lower halves
fill(2, 9, 27, 9, '#');
fill(2, 10, 27, 10, '=');
for (const x of [6, 7, 14, 15, 24, 25]) { put(x, 9, '.'); put(x, 10, '.'); }
// the divider between the graphics desk and the newsroom
fill(10, 1, 10, 1, '=');
fill(10, 2, 10, 8, '|'); put(10, 4, 'E'); put(10, 5, '.'); put(10, 6, '.');
// the walls between archive, office and print room
for (const x of [11, 18]) { fill(x, 11, x, 18, '|'); put(x, 13, 'E'); put(x, 14, '.'); put(x, 15, '.'); }
// the exit
put(28, 5, '.'); put(28, 6, '.');

// wall-mounted things on the wall face (y 1 and y 10)
put(3, 1, 'N');                                   // pinboard with the page proof (clue proof)
put(13, 1, 'w'); put(16, 1, 'w'); put(20, 1, 'k'); // windows onto the harbour, the clock
put(3, 10, 'w'); put(9, 10, 'w');
put(14, 10, '.'); put(21, 10, 'w'); put(27, 10, 'k'); put(12, 10, 'N'); put(17, 10, 'w');

// graphics desk
put(2, 2, 'P'); put(9, 2, 'P'); put(5, 2, 'V'); put(7, 2, 'V');
put(5, 5, 'T'); put(6, 5, 'T');                  // the light table (puzzle burglaries at x 5)
put(2, 7, 'u'); put(3, 8, 'u'); put(9, 8, 'P');
// newsroom
put(12, 2, 'D'); put(13, 2, 'A'); put(16, 2, 'Q'); put(18, 2, 'D'); put(22, 2, 'H'); put(27, 2, 'P');
put(13, 5, 'F'); put(16, 5, 'G'); put(18, 5, 'B');
put(12, 7, 'D'); put(20, 7, 'D'); put(21, 7, 'D'); put(11, 8, 'P'); put(27, 8, 'P'); put(17, 8, 'u');
// archive
put(2, 11, 'S'); put(3, 11, 'Y'); put(4, 11, 'S'); put(9, 11, 'f'); put(10, 11, 'f');
put(7, 13, 'a');
for (const x of [3, 4, 5, 6]) put(x, 16, 'S');
put(10, 17, 'f'); put(2, 18, 'P'); put(10, 18, 'P');
// editor's office
put(12, 11, 'f'); put(17, 11, 'P'); put(14, 13, 'D'); put(15, 13, 'D'); put(12, 18, 'P'); put(17, 18, 'P');
// print room: the press (3 x 2) with a note taped on its right end
put(22, 13, '1'); put(23, 13, '2'); put(24, 13, '3'); put(22, 14, '4'); put(23, 14, '5'); put(24, 14, '6');
put(19, 12, 'O'); put(27, 12, 'O'); put(26, 17, 'u'); put(27, 17, 'u'); put(19, 18, 'P'); put(27, 18, 'P'); put(20, 17, 'O');

const legend = {
  '#': 2, L: 112, R: 113, l: B + 1, r: B + 2, '=': B, '|': 142, E: 143, P: 7,
  w: B + 8, k: B + 9, N: B + 10, D: B + 11, A: B + 12, F: B + 13, G: B + 14, B: B + 15, V: B + 16, T: B + 17,
  S: B + 18, Y: B + 19, f: B + 20, a: B + 21, 1: B + 22, 2: B + 23, 3: B + 24, 4: B + 25, 5: B + 26, 6: B + 27,
  O: B + 28, u: B + 29, Q: B + 30, H: B + 31,
};
const wallData = grid(rows.map((r) => r.join('')), legend);
const inRect = (x, y, x0, y0, x1, y1) => x >= x0 && x <= x1 && y >= y0 && y <= y1;

const floor = [];
for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
  let t = B + 3; // newsroom carpet
  if (inRect(x, y, 2, 1, 9, 8)) t = B + 7; // graphics desk
  if (inRect(x, y, 2, 9, 10, 18) || inRect(x, y, 6, 9, 7, 10)) t = B + 4; // archive
  if (inRect(x, y, 12, 11, 17, 18) || inRect(x, y, 14, 9, 15, 10) || inRect(x, y, 11, 14, 11, 15)) t = B + 6; // office
  if (inRect(x, y, 19, 11, 27, 18) || inRect(x, y, 24, 9, 25, 10) || inRect(x, y, 18, 14, 18, 15)) t = B + 5; // print room
  if (x === 28 && (y === 5 || y === 6)) t = 55; // the exit, a statistics door in the right wall
  floor.push(t);
}
const decor = new Array(W * H).fill(null);

const P = (name, type, x, y, w = 1, h = 2, props) => ({ name, type, x, y, w, h, props });
const objects = [
  P('spawn', 'spawn', 24.5, 5.5, 0, 0),
  P('exit', 'door', 27, 5, 2, 2, { doorTo: 'lobby', facing: 'left' }),
  P('handbook', 'reference', 22, 2),
  ...[['algae', 13, 2], ['harbour', 7, 13], ['burglaries', 5, 5], ['flu', 13, 5], ['gym', 16, 5], ['press', 23, 14]]
    .map(([n, x, y]) => P(n, 'puzzle', x, y, 1, 2, { puzzleId: n })),
  ...[['proof', 3, 1], ['annual-report', 18, 5], ['yearbook', 3, 11], ['minutes', 9, 11], ['logbook', 16, 2], ['editor-note', 24, 14]]
    .map(([n, x, y]) => P(n, 'clue', x, y, 1, 2, { clueId: n })),
];
console.log(writeMap({ root, roomId: 'stats-press', width: W, height: H, layers: { floor, decor, walls: wallData }, objects }));
