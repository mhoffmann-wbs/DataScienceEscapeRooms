import { grid, writeMap, REPO } from './mapkit.mjs';
const root = REPO;
const B = 880;
const W = 30, H = 20;
const d = (n) => '.'.repeat(n);
// x: 0 L, 1 l, 2-11 pump room, 12 wall, 13-19 laboratory, 20 wall, 21-27 foyer, 28 r (exit at y 5-6), 29 R
// y: 2-8 pump room / lab / foyer, 9-10 wall (openings at x 7-8 and 24-25),
//    11-18 bath hall (x 2-13) and spa administration (x 15-27), x 14 wall with an opening at y 15-16
const walls = [
  '#'.repeat(W),
  'L#' + '=w==c==w==' + '=' + '=w=g=w=' + '=' + 'TtTt=k=' + '#R',
  'Ll' + 'P.x......P' + '|' + 'b.b.b.P' + '|' + 'h.....P' + 'rR',
  'Ll' + '....FG....' + '|' + d(7) + '|' + '.....qD' + 'rR',
  'Ll' + 'v........v' + 'E' + d(7) + 'E' + d(7) + 'rR',
  'Ll' + '..s.......' + '.' + d(7) + '.' + d(7) + '.R',
  'Ll' + d(10) + '.' + d(7) + '.' + d(7) + '.R',
  'Ll' + 'P.v.v.v..P' + '|' + 'b.b.b..' + '|' + 'v.v..vP' + 'rR',
  'Ll' + d(10) + '|' + d(7) + '|' + d(7) + 'rR',
  'Ll' + '#####..#####' + '#' + '#########..##' + 'rR',
  'Ll' + '==n==..==w==' + '=' + '=p===w=w=..==' + 'rR',
  'Ll' + 'u.........CP' + '|' + 'S.......P....' + 'rR',
  'Ll' + d(12) + '|' + '....M........' + 'rR',
  'Ll' + 'P..WWWWWW..P' + '|' + d(13) + 'rR',
  'Ll' + 'v..WWWWWW..v' + 'E' + '.v.v.........' + 'rR',
  'Ll' + 'v..WWWWWW..v' + '.' + d(13) + 'rR',
  'Ll' + d(12) + '.' + '.......K.....' + 'rR',
  'Ll' + 'u..........P' + '|' + 'P.....v.v...P' + 'rR',
  'Ll' + 'P....x..x..u' + '|' + d(13) + 'rR',
  '#'.repeat(W),
];
const legend = {
  '#': 2, L: 112, R: 113, l: B + 1, r: B + 2, '=': B, '|': 142, E: 143,
  W: B + 7, F: B + 9, G: B + 10, s: B + 11, T: B + 12, t: B + 13, x: B + 14, v: B + 15, P: B + 16,
  D: B + 17, q: B + 18, c: B + 19, C: B + 20, n: B + 21, b: B + 22, g: B + 23, S: B + 24, M: B + 25,
  p: B + 26, K: B + 27, h: B + 28, u: B + 29, k: B + 30, w: B + 31,
};
const wallData = grid(walls, legend);
const inRect = (x, y, x0, y0, x1, y1) => x >= x0 && x <= x1 && y >= y0 && y <= y1;

const floor = [];
for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
  let t = B + 3; // foyer: marble checker
  if (inRect(x, y, 0, 0, 12, 8) || inRect(x, y, 7, 9, 8, 10)) t = B + 4; // pump room: terrazzo
  if (inRect(x, y, 13, 2, 19, 8)) t = B + 8; // laboratory: linoleum
  if (inRect(x, y, 0, 11, 14, 18)) t = B + 5; // bath hall: small tiles
  if (inRect(x, y, 15, 11, 27, 18)) t = B + 6; // spa administration: parquet
  if (inRect(x, y, 24, 9, 25, 10)) t = B + 3;
  if (x === 28 && (y === 5 || y === 6)) t = 55; // the exit, a statistics door in the right wall
  floor.push(t);
}

// a red runner from the exit through the foyer to the opening into the administration
const decor = new Array(W * H).fill(null);
const runner = new Set();
for (let x = 22; x <= 27; x++) for (const y of [5, 6]) runner.add(`${x},${y}`);
for (let y = 7; y <= 10; y++) for (const x of [24, 25]) runner.add(`${x},${y}`);
const has = (x, y) => runner.has(`${x},${y}`);
for (const key of runner) {
  const [x, y] = key.split(',').map(Number);
  let mask = 0;
  if (!has(x, y - 1)) mask |= 1;
  if (!has(x + 1, y) && x !== 27) mask |= 2;
  if (!has(x, y + 1) && y !== 10) mask |= 4;
  if (!has(x - 1, y)) mask |= 8;
  let t = 144 + mask;
  if (mask === 0) {
    if (!has(x - 1, y - 1)) t = 160;
    else if (!has(x + 1, y - 1)) t = 161;
    else if (!has(x - 1, y + 1)) t = 162;
    else if (!has(x + 1, y + 1)) t = 163;
  }
  decor[y * W + x] = t;
}

const P = (name, type, x, y, w = 1, h = 2, props) => ({ name, type, x, y, w, h, props });
const objects = [
  P('spawn', 'spawn', 24.5, 5.5, 0, 0),
  P('exit', 'door', 27, 5, 2, 2, { doorTo: 'lobby', facing: 'left' }),
  P('handbook', 'reference', 21, 2),
  ...[['poster', 4, 5], ['wall', 22, 1], ['survey', 15, 11], ['diaries', 12, 11], ['lab', 15, 2], ['towns', 19, 12], ['press', 26, 3]]
    .map(([n, x, y]) => P(n, 'puzzle', x, y, 1, 2, { puzzleId: n })),
  ...[['doctor-chart', 6, 1], ['cure-card', 26, 1], ['bath-notice', 4, 10], ['registration', 16, 1], ['clipping', 16, 10], ['fact-box', 22, 16]]
    .map(([n, x, y]) => P(n, 'clue', x, y, 1, 2, { clueId: n })),
];
console.log(writeMap({ root, roomId: 'stats-spa', width: W, height: H, layers: { floor, decor, walls: wallData }, objects }));
