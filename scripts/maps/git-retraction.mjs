import { grid, writeMap, REPO } from './mapkit.mjs';
const root = REPO;
const B = 1136;
const W = 28, H = 19;
// x: 0 L, 1 l (the exit at y 8-9), 2-17 the open-plan lab, 18 divider (openings at y 5-6 and 14-15), 19-25 east part, 26 r, 27 R
// east part: y 2-9 the wet lab (x 19-25), y 10 wall, y 11 wall face, y 12-17 Maren's office
// y: 0 wall top, 1 wall face, 18 wall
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
// the divider between the lab and the east part, two openings
put(18, 1, '=');
fill(18, 2, 18, 17, '|');
for (const y of [5, 6, 14, 15]) put(18, y, '.');
put(18, 4, 'E'); put(18, 13, 'E');
// the wall between the wet lab and the office
fill(19, 10, 25, 10, '#');
fill(19, 11, 25, 11, '=');

// open-plan lab: windows, whiteboard, group photo (clue photo), paper printout (clue printout), wetsuit-free
put(3, 1, 'w'); put(6, 1, 'b'); put(9, 1, 'h'); put(12, 1, 'w'); put(14, 1, 'b'); put(16, 1, 'o');
put(1, 4, 'W'); put(1, 12, 'W');
put(3, 4, 'H');                                     // the handbook lectern
put(2, 2, 'g');
put(7, 4, 'p');                                     // the desk with the printed paper (puzzle submitted)
put(11, 4, 'a');                                    // the analysis workstation (puzzle bisect)
put(6, 10, 'd');                                    // Lukas's desk (puzzle dedupe)
put(11, 10, 'm');                                   // the manuscript desk (puzzle merge)
put(12, 10, 'n');                                   // the cabinet with the sticky note (clue postit)
put(15, 13, 'f');                                   // the plotter (puzzle figure)
put(12, 15, 'D'); put(13, 15, 'D');                 // meeting table
put(15, 8, 'D');
put(17, 9, 'k'); put(17, 10, 'k'); put(17, 11, 'k');
put(16, 17, 'c');                                   // coffee corner
put(17, 17, 'g');
// wet lab: window, wetsuits, jars, fins, aquaria, bench, tank
put(19, 1, 'w'); put(21, 1, 's'); put(23, 1, 'j'); put(25, 1, 'x');
put(20, 3, 'q'); put(23, 3, 'q'); put(24, 8, 'T'); put(23, 8, 'T'); put(25, 3, 't');
// Maren's office: email printout (clue email), harbour window, shelves, computer (puzzle release)
put(21, 11, 'e'); put(24, 11, 'w');
put(19, 12, 'k'); put(20, 12, 'k');
put(23, 14, 'M');
put(25, 17, 'g'); put(25, 12, 'k');

const legend = {
  '#': 2, L: 112, R: 113, l: B + 1, r: B + 2, '=': B, '|': 142, E: 143,
  w: B + 7, W: B + 8, p: B + 9, a: B + 10, d: B + 11, f: B + 12, m: B + 13, n: B + 14, M: B + 15, e: B + 16, o: B + 17,
  h: B + 18, q: B + 19, j: B + 20, b: B + 21, s: B + 22, t: B + 23, k: B + 24, c: B + 25, g: B + 27, D: B + 28,
  T: B + 29, x: B + 30, H: 77,
};
const wallData = grid(rows.map((r) => r.join('')), legend);

const floor = [];
for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
  const wet = x >= 19 && y <= 9;
  let t = wet ? B + 5 : B + 3 + (((x * 7 + y * 13 + x * y) % 5) === 0 ? 1 : 0);
  if (x === 1 && (y === 8 || y === 9)) t = 1040; // the exit, a Cloud door in the left wall
  floor.push(t);
}
const decor = new Array(W * H).fill(null);
const dec = (x, y, t) => { decor[y * W + x] = t; };
dec(3, 8, B + 6); dec(3, 9, B + 6);                 // doormats by the exit
dec(7, 9, B + 6);
dec(6, 9, B + 26);                                  // Lukas's chair
dec(11, 9, B + 26);                                 // chair at the manuscript desk
dec(7, 3, B + 26); dec(11, 3, B + 26);              // chairs at the paper desk and the workstation
dec(15, 9, B + 26);
dec(12, 16, B + 26); dec(13, 16, B + 26);
dec(23, 13, B + 26);                                // Maren's chair
dec(22, 16, B + 31); dec(23, 16, B + 31); dec(24, 16, B + 31);
dec(14, 16, B + 31); dec(15, 16, B + 31);           // rug in the printer corner
dec(21, 7, B + 6);                                  // a rug in the wet lab

const P = (name, type, x, y, w = 1, h = 2, props) => ({ name, type, x, y, w, h, props });
const objects = [
  P('spawn', 'spawn', 4.5, 7.5, 0, 0),
  P('exit', 'door', 1, 8, 2, 2, { doorTo: 'lobby', facing: 'right' }),
  P('handbook', 'reference', 3, 4),
  ...[['submitted', 7, 4], ['bisect', 11, 4], ['dedupe', 6, 10], ['figure', 15, 13], ['merge', 11, 10], ['release', 23, 14]]
    .map(([n, x, y]) => P(n, 'puzzle', x, y, 1, 2, { puzzleId: n })),
  ...[['postit', 12, 10], ['photo', 9, 1], ['printout', 16, 1], ['email', 21, 11]]
    .map(([n, x, y]) => P(n, 'clue', x, y, 1, 2, { clueId: n })),
];
console.log(writeMap({ root, roomId: 'git-retraction', width: W, height: H, layers: { floor, decor, walls: wallData }, objects }));
