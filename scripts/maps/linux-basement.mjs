import { grid, writeMap, REPO } from './mapkit.mjs';
const root = REPO;
const B = 1072;
const W = 28, H = 19;
// x: 0 L, 1 l (the exit at y 8-9), 2-8 anteroom, 9 divider (opening at y 8-9), 10-25 server hall (y 2-10) and ops corner (y 13-17),
//    26 r, 27 R
// y: 0 wall top, 1 wall face, 2-10 server hall, 11 wall (opening at x 17-18), 12 wall face towards the ops corner, 13-17 ops corner, 18 wall
const rows = Array.from({ length: H }, () => Array(W).fill('.'));
const put = (x, y, c) => { rows[y][x] = c; };
const fill = (x0, y0, x1, y1, c) => { for (let y = y0; y <= y1; y++) for (let x = x0; x <= x1; x++) put(x, y, c); };
fill(0, 0, W - 1, 0, '#');
fill(0, 18, W - 1, 18, '#');
for (let y = 1; y <= 17; y++) { put(0, y, 'L'); put(1, y, 'l'); put(26, y, 'r'); put(27, y, 'R'); }
put(1, 1, '#'); put(26, 1, '#');
fill(2, 1, 25, 1, '=');
// the exit (floor tile 1040 below)
put(1, 8, '.'); put(1, 9, '.');
// the divider between the anteroom and the hall / ops corner
put(9, 1, '=');
fill(9, 2, 9, 17, '|'); put(9, 7, 'E'); put(9, 8, '.'); put(9, 9, '.');
// the wall between the hall and the ops corner
fill(10, 11, 25, 11, '#');
fill(10, 12, 25, 12, '=');
for (const x of [17, 18]) { put(x, 11, '.'); put(x, 12, '.'); }

// wall-mounted things on the top wall face (y 1), the face towards the ops corner (y 12) and the left wall
put(2, 1, 'k');                                     // the stopped clock (clue clock)
put(6, 1, 'N');                                     // the noticeboard (clue noticeboard)
put(4, 1, 'e'); put(8, 1, 'x');                     // an emergency lamp, the extinguisher
put(11, 1, 'e'); put(14, 1, 'x'); put(23, 1, 'Q'); put(25, 1, 'e'); // the rules poster (clue rules)
put(12, 12, 'G');                                   // the badge cabinet (puzzle badges)
put(15, 12, 'e'); put(22, 12, 'e');
put(1, 5, 'm'); put(1, 14, 'm');

// anteroom: keypad beside the exit, the handbook, the log printer, coffee
put(2, 6, 'K');                                     // the keypad (puzzle keypad)
put(5, 5, 'H');                                     // the handbook lectern
put(2, 11, 'p');                                    // the log printer (puzzle door-log)
put(8, 2, 'c'); put(8, 12, 'd'); put(3, 15, 'w'); put(8, 16, 'f');
// server hall: racks along the top wall, two rows of tall racks, the UPS console
const topRow = { 10: 'a', 11: 'b', 12: 'a', 13: 'b', 19: 'a', 20: 'b', 21: 'g', 22: 'a', 24: 'b', 25: 'a' };
for (const [x, c] of Object.entries(topRow)) put(Number(x), 2, c);
put(16, 2, 'u');                                    // the UPS console (puzzle ups)
for (const x of [11, 12, 13, 14, 19, 20, 21, 22]) { put(x, 5, 't'); put(x, 6, 'v'); }
put(25, 6, 'g'); put(16, 7, 'w'); put(24, 9, 'w');
// ops corner: the security monitor, Sanna's desk with a chair, the storm printout, a plant
put(14, 14, 'V');                                   // the security monitor (puzzle monitor)
put(20, 14, 'S'); put(20, 15, 'h');                 // Sanna's desk (puzzle handover)
put(24, 14, 'T');                                   // the storm warning (clue storm)
put(25, 17, 'f'); put(11, 17, 'w');

const legend = {
  '#': 2, L: 112, R: 113, l: B + 1, r: B + 2, '=': B, '|': 142, E: 143,
  k: B + 17, N: B + 18, e: B + 21, x: B + 25, Q: B + 20, G: B + 15, m: B + 30, K: B + 16, H: 77, p: B + 12, c: B + 22,
  d: B + 29, w: B + 24, f: B + 26, a: B + 7, b: B + 8, g: B + 28, u: B + 13, t: B + 9, v: B + 10, V: B + 14, S: B + 11,
  h: B + 23, T: B + 19,
};
const wallData = grid(rows.map((r) => r.join('')), legend);

const floor = [];
for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
  let t = B + 3 + (((x * 7 + y * 13 + x * y) % 5) === 0 ? 1 : 0);
  if (x === 1 && (y === 8 || y === 9)) t = 1040; // the exit, a Cloud door in the left wall
  floor.push(t);
}
const decor = new Array(W * H).fill(null);
const dec = (x, y, t) => { decor[y * W + x] = t; };
for (let x = 10; x <= 25; x++) { dec(x, 4, B + 6); dec(x, 8, B + 5); }
for (const [x, y] of [[3, 8], [3, 9], [4, 9], [4, 10]]) dec(x, y, B + 31);
for (const [x, y] of [[4, 2], [2, 5], [2, 14], [15, 13], [22, 13]]) dec(x, y, B + 27);

const P = (name, type, x, y, w = 1, h = 2, props) => ({ name, type, x, y, w, h, props });
const objects = [
  P('spawn', 'spawn', 4.5, 8.5, 0, 0),
  P('exit', 'door', 1, 8, 2, 2, { doorTo: 'lobby', facing: 'right' }),
  P('handbook', 'reference', 5, 5),
  ...[['handover', 20, 14], ['door-log', 2, 11], ['ups', 16, 2], ['monitor', 14, 14], ['badges', 12, 12], ['keypad', 2, 6]]
    .map(([n, x, y]) => P(n, 'puzzle', x, y, 1, 2, { puzzleId: n })),
  ...[['clock', 2, 1], ['noticeboard', 6, 1], ['storm', 24, 14], ['rules', 23, 1]]
    .map(([n, x, y]) => P(n, 'clue', x, y, 1, 2, { clueId: n })),
];
console.log(writeMap({ root, roomId: 'linux-basement', width: W, height: H, layers: { floor, decor, walls: wallData }, objects }));
