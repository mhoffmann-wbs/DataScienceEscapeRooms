import { grid, writeMap, REPO } from './mapkit.mjs';
const root = REPO;
const B = 848;
const W = 30, H = 20;
const d = (n) => '.'.repeat(n);
// x: 0 L, 1 l, 2-9 board room, 10 wall, 11-18 entrance hall, 19 wall, 20-27 call centre, 28 r, 29 R
// y: 2-7 board room / hall / call centre, 8-9 wall (the hall opens at x 11-14), 10-18 fraud desk (x 2-14) and server room (x 16-27), x 15 wall
const walls = [
  '#'.repeat(W),
  'L#' + '=w=Ss=w=' + '=' + 'w==DD==w' + '=' + '=c=w==w=' + '#R',
  'Ll' + 'P......P' + '|' + '......PC' + '|' + d(8) + 'rR',
  'Ll' + d(8) + '|' + '.H......' + '|' + '.d.d.X..' + 'rR',
  'Ll' + '..hTth..' + 'E' + d(8) + 'E' + '.h.h....' + 'rR',
  'Ll' + '...hh...' + '.' + d(8) + '.' + d(8) + 'rR',
  'Ll' + 'b.......' + '.' + d(8) + '.' + '.d.d.d..' + 'rR',
  'Ll' + '.......P' + '|' + 'P......P' + '|' + '.h.h.h.P' + 'rR',
  'Ll' + '#'.repeat(8) + '#' + '....' + '####' + '#' + '#'.repeat(8) + 'rR',
  'Ll' + '=MN=u=q==' + '....' + '==p=V=m======' + 'rR',
  'Ll' + d(13) + '|' + d(12) + 'rR',
  'Ll' + '.a.a.A...K...' + '|' + '.k.k.k....k.' + 'rR',
  'Ll' + '.h.h.h.......' + 'E' + '.k.k.k....k.' + 'rR',
  'Ll' + d(13) + '.' + d(12) + 'rR',
  'Ll' + '.a.a.a.......' + '.' + '........G...' + 'rR',
  'Ll' + '.h.h.h.......' + '|' + d(12) + 'rR',
  'Ll' + d(13) + '|' + '.k.k.k....k.' + 'rR',
  'Ll' + '.........hCP.' + '|' + d(12) + 'rR',
  'Ll' + 'P............' + '|' + 'P..........P' + 'rR',
  '#'.repeat(W),
];
const legend = {
  '#': 2, L: 112, R: 113, l: B + 1, r: B + 2, '=': B, '|': 142, E: 143, D: 193, P: 7,
  a: B + 8, M: B + 9, N: B + 10, V: B + 11, w: B + 12, S: B + 13, s: B + 14, b: B + 15, u: B + 16, q: B + 17, d: B + 18,
  p: B + 19, m: B + 20, G: B + 21, k: B + 22, K: B + 23, C: B + 24, c: B + 25, T: B + 26, t: B + 27, h: B + 28, H: B + 29,
  X: B + 30, A: B + 31,
};
const wallData = grid(walls, legend);
const inRect = (x, y, x0, y0, x1, y1) => x >= x0 && x <= x1 && y >= y0 && y <= y1;

const floor = [];
for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
  let t = B + 4;
  if (inRect(x, y, 2, 2, 9, 7)) t = B + 5;
  if (inRect(x, y, 10, 5, 10, 6) || inRect(x, y, 11, 2, 18, 9) || inRect(x, y, 19, 5, 19, 6)) t = B + 3;
  if (inRect(x, y, 20, 2, 27, 7)) t = B + 7;
  if (inRect(x, y, 15, 13, 27, 18)) t = B + 6;
  if (inRect(x, y, 16, 10, 27, 12)) t = B + 6;
  floor.push(t);
}
const decor = new Array(W * H).fill(null);
const above = new Array(W * H).fill(null);

const P = (name, type, x, y, w = 1, h = 2, props) => ({ name, type, x, y, w, h, props });
const objects = [
  P('spawn', 'spawn', 14.5, 4.5, 0, 0),
  P('exit', 'door', 14, 1, 2, 2, { doorTo: 'lobby' }),
  P('handbook', 'reference', 12, 3),
  ...[['slide', 5, 4], ['brochure', 2, 6], ['folds', 7, 11], ['customers', 11, 11], ['calls', 25, 3], ['golive', 24, 14]]
    .map(([n, x, y]) => P(n, 'puzzle', x, y, 1, 2, { puzzleId: n })),
  ...[['vendor-report', 6, 4], ['audit-rule', 6, 9], ['complaints', 8, 9], ['call-script', 21, 1], ['price-list', 17, 9],
      ['board-memo', 21, 9]]
    .map(([n, x, y]) => P(n, 'clue', x, y, 1, 2, { clueId: n })),
];
console.log(writeMap({ root, roomId: 'ml-fraud', width: W, height: H, layers: { floor, decor, walls: wallData, above }, objects }));
