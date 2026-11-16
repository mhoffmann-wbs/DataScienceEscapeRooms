import { grid, writeMap, REPO } from './mapkit.mjs';
const root = REPO;
const B = 752;
const W = 30, H = 20;
const d = (n) => '.'.repeat(n);
// x: 0 L, 1 l, 2-9 map room, 10 wall, 11-18 boot room (entrance hall), 19 wall, 20-27 apprentices' workshop, 28 r, 29 R
// y: 2-7 map room / hall / workshop, 8-9 wall (the hall opens at x 11-14), 10-18 forecasters' room (x 2-14) and radio room (x 16-27), x 15 wall
const walls = [
  '#'.repeat(W),
  'L#' + '=mM=f=j=' + '=' + 'w=nDDb=w' + '=' + '=a=w=s=w' + '#R',
  'Ll' + 'I.F....P' + '|' + 'S......K' + '|' + 'K...W..K' + 'rR',
  'Ll' + '..Y.....' + '|' + '.h.....P' + '|' + '....Y...' + 'rR',
  'Ll' + '........' + 'E' + d(8) + 'E' + '........' + 'rR',
  'Ll' + '.d..d...' + '.' + d(8) + '.' + d(8) + 'rR',
  'Ll' + '.Y..Y...' + '.' + d(8) + '.' + '.W....W.' + 'rR',
  'Ll' + 'P.......' + '|' + 'K......P' + '|' + 'P......P' + 'rR',
  'Ll' + '#'.repeat(8) + '#' + '....' + '####' + '#' + '#'.repeat(8) + 'rR',
  'Ll' + '=g=w==w==' + '....' + '==w=t=w==w===' + 'rR',
  'Ll' + d(13) + '|' + 'S.....c..C..' + 'rR',
  'Ll' + '.d.d.d.d.d.T.' + '|' + d(12) + 'rR',
  'Ll' + '.Y.Y.Y.Y.Y.Y.' + 'E' + '...........I' + 'rR',
  'Ll' + d(13) + '.' + d(12) + 'rR',
  'Ll' + '......o......' + '.' + '..d...Q.X...' + 'rR',
  'Ll' + '.....YYY.....' + '|' + '..Y.....Y...' + 'rR',
  'Ll' + d(13) + '|' + 'K' + d(11) + 'rR',
  'Ll' + d(13) + '|' + '....W.......' + 'rR',
  'Ll' + 'P' + d(12) + '|' + d(11) + 'PrR',
  '#'.repeat(W),
];
const legend = {
  '#': 2, L: 112, R: 113, l: B + 1, r: B + 2, '=': B, '|': 142, E: 143, D: 193,
  w: B + 9, f: B + 10, m: B + 12, M: B + 13, j: B + 14, n: B + 15, b: B + 16, g: B + 17, s: B + 18, a: B + 19, t: B + 21,
  d: B + 8, S: B + 11, c: B + 20, T: B + 22, o: B + 23, F: B + 24, W: B + 25, C: B + 26, X: B + 27, Q: B + 28, K: B + 29, I: B + 30, Y: B + 31,
  P: 7, h: 77,
};
const wallData = grid(walls, legend);
const inRect = (x, y, x0, y0, x1, y1) => x >= x0 && x <= x1 && y >= y0 && y <= y1;

const floor = [];
for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
  let t = B + 4;
  if (inRect(x, y, 2, 2, 9, 7)) t = B + 5;
  if (inRect(x, y, 10, 5, 10, 6) || inRect(x, y, 11, 2, 18, 9) || inRect(x, y, 19, 5, 19, 6)) t = B + 3;
  if (inRect(x, y, 20, 2, 27, 7)) t = B + 7;
  if (inRect(x, y, 16, 10, 27, 18)) t = B + 6;
  floor.push(t);
}
const decor = new Array(W * H).fill(null);
const above = new Array(W * H).fill(null);

const P = (name, type, x, y, w = 1, h = 2, props) => ({ name, type, x, y, w, h, props });
const objects = [
  P('spawn', 'spawn', 14.5, 4.5, 0, 0),
  P('exit', 'door', 14, 1, 2, 2, { doorTo: 'lobby' }),
  P('handbook', 'reference', 12, 3),
  ...[['forecasters', 13, 11], ['committee', 8, 14], ['forest', 4, 2], ['apprentices', 24, 2], ['council', 25, 10], ['bulletin', 24, 14]]
    .map(([n, x, y]) => P(n, 'puzzle', x, y, 1, 2, { puzzleId: n })),
  ...[['office-rule', 13, 1], ['measurement-board', 16, 1], ['logbooks', 3, 9], ['jury-poster', 8, 1], ['apprentice-board', 21, 1],
      ['council-minutes', 22, 10], ['bulletin-standard', 19, 9]]
    .map(([n, x, y]) => P(n, 'clue', x, y, 1, 2, { clueId: n })),
];
console.log(writeMap({ root, roomId: 'ml-avalanche', width: W, height: H, layers: { floor, decor, walls: wallData, above }, objects }));
