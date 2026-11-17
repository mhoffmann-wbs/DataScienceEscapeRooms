import { grid, writeMap, REPO } from './mapkit.mjs';
const root = REPO;
const B = 1008;
const W = 30, H = 20;
const d = (n) => '.'.repeat(n);
// Hochfirn weather station.
// x: 0 L, 1 l, 2-9 instrument room, 10 wall, 11-17 entrance hall (exit at 14-15 in the top wall), 18 wall,
//    19-27 observer's office, 28 r, 29 R
// y: 2-8 instrument room / hall / office, 9-10 wall (openings at x 7-8, 14-15 and 23-24),
//    11-18 archive (x 2-15) and kitchen (x 17-27), x 16 wall with an opening at y 14-15
const walls = [
  '#'.repeat(W),
  'L#' + '==fw==k=' + '=' + 'c=xDDzb' + '=' + '=w===w===' + '#R',
  'Ll' + '.C....M.' + '|' + '.Q....H' + '|' + '.O...A..S' + 'rR',
  'Ll' + d(8) + '|' + d(7) + '|' + d(9) + 'rR',
  'Ll' + d(8) + 'E' + d(7) + 'E' + d(9) + 'rR',
  'Ll' + d(8) + '.' + d(7) + '.' + d(9) + 'rR',
  'Ll' + d(8) + '.' + d(7) + '.' + d(9) + 'rR',
  'Ll' + 'a.......' + '|' + d(7) + '|' + 'g........' + 'rR',
  'Ll' + d(8) + '|' + d(7) + '|' + d(9) + 'rR',
  'Ll' + '#####..#####..#######..###' + 'rR',
  'Ll' + '=w==m..=====..==w====..=w=' + 'rR',
  'Ll' + '.T.P..........' + '|' + 'KK.ss......' + 'rR',
  'Ll' + d(14) + '|' + d(11) + 'rR',
  'Ll' + d(14) + 'E' + d(11) + 'rR',
  'Ll' + '.yyyyYyyyyy...' + '.' + '...hth.....' + 'rR',
  'Ll' + d(14) + '.' + d(11) + 'rR',
  'Ll' + d(14) + '|' + d(11) + 'rR',
  'Ll' + '.yyyy..yyyy...' + '|' + '.........KK' + 'rR',
  'Ll' + d(14) + '|' + d(11) + 'rR',
  '#'.repeat(W),
];
const legend = {
  '#': 2, L: 112, R: 113, l: B + 1, r: B + 2, '=': B, '|': 142, E: 143, D: 5,
  w: B + 6, M: B + 7, C: B + 8, f: B + 9, k: B + 10, O: B + 11, A: B + 12, S: B + 13, Q: B + 14, c: B + 15,
  Y: B + 16, y: B + 17, T: B + 18, P: B + 19, m: B + 20, H: B + 21, b: B + 22, g: B + 23, K: B + 24, s: B + 25,
  t: B + 26, h: B + 27, x: B + 28, z: B + 29, a: B + 30,
};
const wallData = grid(walls, legend);
const inRect = (x, y, x0, y0, x1, y1) => x >= x0 && x <= x1 && y >= y0 && y <= y1;

const floor = [];
for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
  let t = B + 3; // office and archive: pine boards
  if (inRect(x, y, 0, 0, 17, 8) || inRect(x, y, 18, 0, 18, 1)) t = B + 4; // instrument room and hall: slate
  if (inRect(x, y, 17, 11, 29, 19) || inRect(x, y, 16, 14, 16, 15) || inRect(x, y, 23, 9, 24, 10)) t = B + 5; // kitchen
  floor.push(t);
}

// a rag rug in the office, in front of the stove
const decor = new Array(W * H).fill(null);
for (const [x, y] of [[23, 5], [24, 5]]) decor[y * W + x] = B + 31;

const P = (name, type, x, y, w = 1, h = 2, props) => ({ name, type, x, y, w, h, props });
const objects = [
  P('spawn', 'spawn', 14.5, 4.5, 0, 0),
  P('exit', 'door', 14, 1, 2, 2, { doorTo: 'lobby' }),
  P('handbook', 'reference', 17, 2),
  ...[['register', 3, 2], ['mast', 8, 2], ['logbook', 20, 2], ['yearbook', 7, 14], ['website', 5, 11], ['radio', 12, 2]]
    .map(([n, x, y]) => P(n, 'puzzle', x, y, 1, 2, { puzzleId: n })),
  ...[['mast-photo', 4, 1], ['code-card', 11, 1], ['letter', 24, 2], ['preface', 3, 11], ['wall-map', 6, 10]]
    .map(([n, x, y]) => P(n, 'clue', x, y, 1, 2, { clueId: n })),
];
console.log(writeMap({ root, roomId: 'pandas-weather', width: W, height: H, layers: { floor, decor, walls: wallData }, objects }));
