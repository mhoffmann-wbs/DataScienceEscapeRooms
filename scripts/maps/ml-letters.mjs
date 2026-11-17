import { grid, writeMap, REPO } from './mapkit.mjs';
const root = REPO;
const B = 912;
const W = 26, H = 18;
const d = (n) => '.'.repeat(n);
// x: 0 L, 1 l, 2-14 public hall, 15 wall, 16-23 sorting room, 24 r, 25 R
// y: 2-9 hall and sorting room (x 15 opens at y 5-6), 10-11 wall (opens at x 6-8), 12-16 back office across the width
const walls = [
  '#'.repeat(W),
  'L#' + '=NW===DD=KO==' + '=' + '=CcH=SS=' + '#R',
  'Ll' + '........X.G..' + '|' + d(8) + 'rR',
  'Ll' + d(13) + '|' + '.FfFf...' + 'rR',
  'Ll' + '.TTAYTT......' + 'E' + d(8) + 'rR',
  'Ll' + d(13) + '.' + '......m.' + 'rR',
  'Ll' + '.Z.......Q...' + '.' + d(8) + 'rR',
  'Ll' + '.h.......h...' + '|' + d(8) + 'rR',
  'Ll' + d(13) + '|' + 's......s' + 'rR',
  'Ll' + 's...........s' + '|' + 'ss......' + 'rR',
  'Ll' + '####...######' + '#' + '########' + 'rR',
  'Ll' + '==W=...==S===' + '=' + '==M==W==' + 'rR',
  'Ll' + d(13) + '.' + '.V......' + 'rR',
  'Ll' + d(13) + '.' + d(8) + 'rR',
  'Ll' + '..b.b........' + '.' + 'm.....s.' + 'rR',
  'Ll' + d(13) + '.' + d(8) + 'rR',
  'Ll' + 's............' + '.' + '.......s' + 'rR',
  '#'.repeat(W),
];
const legend = {
  '#': 2, L: 112, R: 113, l: B + 1, r: B + 2, '=': B, '|': 142, E: 143, D: 193,
  T: B + 7, A: B + 8, Y: B + 9, F: B + 10, f: B + 11, Q: B + 12, Z: B + 13, C: B + 14, c: B + 15, X: B + 16, N: B + 17,
  V: B + 18, M: B + 19, G: B + 20, W: B + 21, s: B + 22, S: B + 23, h: B + 24, K: B + 25, m: B + 26, b: B + 28,
  H: B + 29, O: B + 31,
};
const wallData = grid(walls, legend);
const inRect = (x, y, x0, y0, x1, y1) => x >= x0 && x <= x1 && y >= y0 && y <= y1;

const floor = [];
for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
  let t = B + 3;
  if (inRect(x, y, 15, 5, 23, 9) || inRect(x, y, 16, 1, 23, 9)) t = B + 4;
  if (inRect(x, y, 2, 11, 23, 17) || inRect(x, y, 6, 10, 8, 10)) t = B + 5;
  floor.push(t);
}
const decor = new Array(W * H).fill(null);
const at = (x, y) => y * W + x;
decor[at(8, 2)] = B + 6;
decor[at(9, 2)] = B + 6;
for (let x = 6; x <= 8; x++) for (let y = 10; y <= 13; y++) decor[at(x, y)] = B + 30;
for (let x = 9; x <= 17; x++) decor[at(x, 13)] = B + 30;
const above = new Array(W * H).fill(null);
for (const [x, y] of [[5, 3], [11, 5], [19, 5], [11, 15], [20, 15]]) above[at(x, y)] = B + 27;

const P = (name, type, x, y, w = 1, h = 2, props) => ({ name, type, x, y, w, h, props });
const objects = [
  P('spawn', 'spawn', 9, 3.5, 0, 0),
  P('exit', 'door', 8, 1, 2, 2, { doorTo: 'lobby' }),
  P('handbook', 'reference', 12, 2),
  ...[['postmarks', 17, 3], ['tally', 3, 6], ['phrase', 11, 6], ['odd', 17, 1], ['trial', 5, 4], ['verdict', 17, 12]]
    .map(([n, x, y]) => P(n, 'puzzle', x, y, 1, 2, { puzzleId: n })),
  ...[['collection-card', 10, 2], ['noticeboard', 3, 1], ['theo-note', 6, 4], ['magistrate-letter', 18, 11]]
    .map(([n, x, y]) => P(n, 'clue', x, y, 1, 2, { clueId: n })),
];
console.log(writeMap({ root, roomId: 'ml-letters', width: W, height: H, layers: { floor, decor, walls: wallData, above }, objects }));
