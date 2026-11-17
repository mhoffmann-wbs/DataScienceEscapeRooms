import { grid, writeMap, REPO } from './mapkit.mjs';
const root = REPO;
const B = 944;
const W = 30, H = 20;
const d = (n) => '.'.repeat(n);
// x: 0 L, 1 l, 2-9 boardroom, 10 wall, 11-18 counter hall, 19 wall, 20-27 credit office, 28 r, 29 R
// y: 2-7 boardroom / hall / credit office, 8-9 wall (the hall opens at x 11-14), 10-18 archive (x 2-14) and data
// corner (x 16-27), x 15 wall
const walls = [
  '#'.repeat(W),
  'L#' + '=F=GS=F=' + '=' + '=w=DD=w=' + '=' + '=Y=K====' + '#R',
  'Ll' + 'P......P' + '|' + 'P......P' + '|' + d(8) + 'rR',
  'Ll' + '..cccc..' + '|' + '.H......' + '|' + '.d..e..o' + 'rR',
  'Ll' + '..[mM]..' + 'E' + d(8) + 'E' + '.u..u..u' + 'rR',
  'Ll' + '..uuuu..' + '.' + d(8) + '.' + d(8) + 'rR',
  'Ll' + d(8) + '.' + '.CC..Q..' + '.' + '.o..o...' + 'rR',
  'Ll' + 'P......P' + '|' + '.......P' + '|' + '.u..u..P' + 'rR',
  'Ll' + '#'.repeat(8) + '#' + '....' + '####' + '#' + '#'.repeat(8) + 'rR',
  'Ll' + '===N==F==' + '....' + '=========Tt==' + 'rR',
  'Ll' + 'ff.....ff....' + '|' + d(12) + 'rR',
  'Ll' + d(13) + '|' + '.o.o....V...' + 'rR',
  'Ll' + '..B.....a....' + 'E' + '.u.u....u...' + 'rR',
  'Ll' + '........u....' + '.' + d(12) + 'rR',
  'Ll' + d(13) + '.' + '.o.o........' + 'rR',
  'Ll' + 'f............' + '|' + '.u.u........' + 'rR',
  'Ll' + 'f....ff.ff...' + '|' + d(12) + 'rR',
  'Ll' + 'f............' + '|' + d(12) + 'rR',
  'Ll' + 'P...........P' + '|' + 'P..........P' + 'rR',
  '#'.repeat(W),
];
const legend = {
  '#': 2, L: 112, R: 113, l: B + 1, r: B + 2, '=': B, '|': 142, E: 143, D: 193, P: 7, w: B + 31,
  '[': B + 8, m: B + 9, ']': B + 10, M: B + 30, c: B + 11, u: B + 12, F: B + 13, G: B + 14, S: B + 15, N: B + 16,
  f: B + 17, B: B + 18, a: B + 19, V: B + 20, T: B + 21, t: B + 22, d: B + 23, e: B + 24, Y: B + 25, K: B + 26,
  Q: B + 27, C: B + 28, H: B + 29, o: B + 31,
};
// a window would need its own tile; the hall's wall shows two more founders instead
legend.w = B + 13;
const wallData = grid(walls, legend);
const inRect = (x, y, x0, y0, x1, y1) => x >= x0 && x <= x1 && y >= y0 && y <= y1;

const floor = [];
for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
  let t = B + 6;
  if (inRect(x, y, 2, 2, 9, 7)) t = B + 4;
  if (inRect(x, y, 10, 5, 10, 6) || inRect(x, y, 11, 2, 18, 9) || inRect(x, y, 19, 5, 19, 6)) t = B + 3;
  if (inRect(x, y, 20, 2, 27, 7)) t = B + 5;
  if (inRect(x, y, 16, 10, 27, 18) || inRect(x, y, 15, 13, 15, 14)) t = B + 7;
  floor.push(t);
}
const decor = new Array(W * H).fill(null);
const above = new Array(W * H).fill(null);

const P = (name, type, x, y, w = 1, h = 2, props) => ({ name, type, x, y, w, h, props });
const objects = [
  P('spawn', 'spawn', 14.5, 4.5, 0, 0),
  P('exit', 'door', 14, 1, 2, 2, { doorTo: 'lobby' }),
  P('handbook', 'reference', 12, 3),
  ...[['importance', 24, 11], ['sheet', 24, 3], ['leyla', 21, 3], ['register', 4, 12], ['audit', 10, 12], ['committee', 6, 4]]
    .map(([n, x, y]) => P(n, 'puzzle', x, y, 1, 2, { puzzleId: n })),
  ...[['founders-photo', 5, 1], ['statute', 6, 1], ['leyla-letter', 21, 1], ['lending-policy', 23, 1],
      ['application-form', 16, 6], ['newspaper', 5, 9]]
    .map(([n, x, y]) => P(n, 'clue', x, y, 1, 2, { clueId: n })),
];
console.log(writeMap({ root, roomId: 'ml-loans', width: W, height: H, layers: { floor, decor, walls: wallData, above }, objects }));
