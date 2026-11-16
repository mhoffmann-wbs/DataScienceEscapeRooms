import { grid, writeMap, REPO } from './mapkit.mjs';
const root = REPO;
const B = 816;
const W = 30, H = 20;
// Krautbox's converted warehouse kitchen. x: 0 L, 1 m, 2-27 floor, 28 r (the exit at rows 14-15), 29 R.
// Rows 2-7: the open-plan office (x 2-13) and the pitch corner (x 16-27); rows 8-11: the packing line;
// rows 12-13: the test kitchen's wall (x 2-11), with the kitchen below it (rows 14-18) and the entrance lounge to its right.
const blank = () => '.'.repeat(26);
/** One row: 26 cells for x 2-27, filled from `cells` ({ x: char }), framed by the side walls. */
const row = (cells, left = 'Lm', right = 'rR', base = blank()) => {
  const r = base.split('');
  for (const [x, ch] of Object.entries(cells)) r[Number(x) - 2] = ch;
  return left + r.join('') + right;
};
const kitchenWall = (ch) => ch.repeat(10) + '.'.repeat(16);
const walls = [
  '#'.repeat(W),
  'L#' + '=WAa=W=F=W=N=W==W=Pp=W=T=W' + '#R',
  row({ 2: 'Y', 16: 'Q', 27: 'Y' }),
  row({}),
  row({ 3: 'K', 7: 'G', 11: 'D', 18: 'b', 23: 'b' }),
  row({ 3: 'c', 7: 'c', 11: 'c', 20: 'S' }),
  row({ 25: 'b', 17: 'c' }),
  row({ 2: 'Y', 13: 'Y' }),
  row({}),
  row({ 2: 'X', 3: 'X', 5: 'C', 6: 'C', 9: 'V', 11: 'U', 12: 'U', 15: 'k', 17: 'C', 19: 'X', 20: 'X', 23: 'C', 26: 'U', 27: 'U' }),
  row({}),
  row({}),
  row({ 24: 'h' }, 'Lm', 'rR', kitchenWall('#')),
  row({ 4: 'Z' }, 'Lm', 'rR', kitchenWall('=')),
  row({ 3: 'O', 4: 'U', 8: 'f' }, 'Lm', '%R'),
  row({}, 'Lm', '%R'),
  row({ 5: 'U', 6: 'U', 17: 'X', 18: 'X' }),
  row({ 21: 'C', 22: 'C', 14: 'b', 15: 'b' }),
  row({ 2: 'Y', 11: 'Y', 14: 'Y', 27: 'Y' }),
  '#'.repeat(W),
];
const legend = {
  '#': 2, L: 112, R: 113, m: B + 1, r: B + 2, '=': B, '%': null,
  W: B + 27, A: B + 15, a: B + 16, F: B + 17, N: B + 18, P: B + 12, p: B + 13, T: B + 14, Z: B + 22,
  S: B + 8, D: B + 9, K: B + 10, V: B + 11, Q: B + 19, C: B + 20, X: B + 21, U: B + 23, O: B + 24, k: B + 25, f: B + 26,
  G: B + 28, Y: B + 29, b: B + 30, c: 224, h: 77,
};
const wallData = grid(walls, legend);
const inRect = (x, y, x0, y0, x1, y1) => x >= x0 && x <= x1 && y >= y0 && y <= y1;

const floor = [];
for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
  let t = B + 3;
  if (inRect(x, y, 2, 2, 13, 7)) t = B + 5;
  if (inRect(x, y, 2, 8, 27, 11)) t = B + 6;
  if (inRect(x, y, 2, 14, 11, 18)) t = B + 4;
  if (x === 28 && (y === 14 || y === 15)) t = 182;
  floor.push(t);
}
const decor = new Array(W * H).fill(null);
const above = new Array(W * H).fill(null);
const put = (layer, t, ...cs) => cs.forEach(([x, y]) => (layer[y * W + x] = t));
for (let x = 2; x <= 27; x++) put(decor, B + 7, [x, 8]);
put(above, B + 31, [5, 3], [9, 3], [18, 3], [23, 3], [7, 10], [14, 10], [21, 10], [6, 15], [20, 14]);

const P = (name, type, x, y, w = 1, h = 2, props) => ({ name, type, x, y, w, h, props });
const objects = [
  P('spawn', 'spawn', 25.5, 15.5, 0, 0),
  P('exit', 'door', 27, 14, 2, 2, { doorTo: 'lobby', facing: 'left' }),
  P('handbook', 'reference', 24, 12),
  ...[['dashboard', 25, 1], ['funnel', 7, 4], ['cohorts', 3, 4], ['basket', 9, 9], ['channels', 11, 4], ['deck', 20, 5]]
    .map(([n, x, y]) => P(n, 'puzzle', x, y, 1, 2, { puzzleId: n })),
  ...[['metrics-board', 4, 1], ['funnel-poster', 9, 1], ['marketing-wall', 13, 1], ['pitch-slide', 20, 1], ['investor-email', 16, 2],
      ['kim-notebook', 15, 9], ['finance-note', 8, 14]]
    .map(([n, x, y]) => P(n, 'clue', x, y, 1, 2, { clueId: n })),
];
console.log(writeMap({ root, roomId: 'sql-metrics', width: W, height: H, layers: { floor, decor, walls: wallData, above }, objects }));
