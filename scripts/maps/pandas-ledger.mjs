// The Inherited Ledger (pandas-ledger): 30 x 20.
// Top row: the registrar's office (west), the entrance hall with the exit (centre), the insurer's meeting room (east).
// Bottom row: the archive (west), the depot (centre, reached from the hall), the director's office (east).
import { writeMap, REPO } from './mapkit.mjs';
const ROOT = REPO;
const B = 784;
const W = 30, H = 20;
const layer = () => new Array(W * H).fill(null);
const floor = layer(), decor = layer(), walls = layer(), above = layer();
const put = (L, t, ...cells) => cells.forEach(([x, y]) => (L[y * W + x] = t));
const fill = (L, t, x0, y0, x1, y1) => { for (let y = y0; y <= y1; y++) for (let x = x0; x <= x1; x++) put(L, t, [x, y]); };

// tiles
const WALL = B, WALL_L = B + 1, WALL_R = B + 2, TERRAZZO = B + 3, LINO = B + 4, OAK = B + 5, CONCRETE = B + 6, CARPET = B + 7;
const LANDSCAPE = B + 8, PORTRAIT = B + 9, HARBOUR = B + 10, PLAQUE = B + 11, RULE = B + 12, MEMO = B + 13;
const CATALOGUE = B + 14, ACCESS_PC = B + 15, JONAS = B + 16, INSURER = B + 17, BINDER = B + 18, DIRECTOR = B + 19;
const SAFE = B + 20, RACK = B + 21, CRATE = B + 22, WRAPPED = B + 23, LEDGERS = B + 24, SHELF = B + 25;
const BENCH = B + 26, CHAIR = B + 27, STANCHION = B + 28, BUST = B + 29, WINDOW = B + 30, FIG = B + 31;
const TOP = 2, DIV = 142, DIV_END = 143, DOOR = 5, LECTERN = 77;

// outer walls
fill(walls, TOP, 0, 0, W - 1, 0);
fill(walls, TOP, 0, H - 1, W - 1, H - 1);
fill(walls, 112, 0, 1, 0, H - 2);
fill(walls, 113, W - 1, 1, W - 1, H - 2);
fill(walls, WALL, 2, 1, W - 3, 1);
fill(walls, WALL_L, 1, 1, 1, H - 2);
fill(walls, WALL_R, W - 2, 1, W - 2, H - 2);
put(walls, TOP, [1, 0], [W - 2, 0]);

/** An inner wall running down column x from y0 to y1, with openings (rows) left free. */
const vwall = (x, y0, y1, openings = []) => {
  for (let y = y0; y <= y1; y++) {
    if (openings.includes(y)) continue;
    put(walls, openings.includes(y + 1) ? DIV_END : DIV, [x, y]);
  }
};
/** An inner wall across the room: wall top on row y, wall front on y + 1, openings (columns) free. */
const hwall = (x0, x1, y, openings = []) => {
  for (let x = x0; x <= x1; x++) {
    if (openings.includes(x)) continue;
    put(walls, TOP, [x, y]);
    put(walls, WALL, [x, y + 1]);
  }
};
vwall(10, 2, 8, [5, 6]);          // registrar's office | hall
vwall(19, 2, 8, [5, 6]);          // hall | meeting room
hwall(2, 27, 9, [5, 6, 14, 15]);  // top rooms | bottom rooms (office -> archive, hall -> depot)
vwall(13, 11, 18, [14, 15]);      // archive | depot
vwall(21, 11, 18, [14, 15]);      // depot | director's office

// floors by area, thresholds in the openings
fill(floor, LINO, 2, 2, 9, 8);
fill(floor, TERRAZZO, 11, 2, 18, 8);
fill(floor, LINO, 20, 2, 27, 8);
fill(floor, OAK, 2, 11, 12, 18);
fill(floor, CONCRETE, 14, 11, 20, 18);
fill(floor, CARPET, 22, 11, 27, 18);
put(floor, TERRAZZO, [10, 5], [10, 6], [19, 5], [19, 6], [14, 9], [15, 9], [14, 10], [15, 10]);
put(floor, OAK, [5, 9], [6, 9], [5, 10], [6, 10], [13, 14], [13, 15]);
put(floor, CARPET, [21, 14], [21, 15]);

// --- entrance hall
put(walls, DOOR, [14, 1], [15, 1]);
put(walls, PORTRAIT, [12, 1]);
put(walls, PLAQUE, [17, 1]);
put(walls, LANDSCAPE, [11, 1]);
put(walls, HARBOUR, [18, 1]);
put(walls, LECTERN, [12, 3]);
put(walls, BENCH, [13, 6], [16, 6]);
put(walls, STANCHION, [11, 3], [18, 3]);
put(walls, BUST, [11, 8], [18, 8]);

// --- registrar's office
put(walls, WINDOW, [3, 1], [8, 1]);
put(walls, RULE, [6, 1]);
put(walls, JONAS, [4, 3]);
put(walls, CHAIR, [4, 4]);
put(walls, 8, [5, 3]);
put(walls, SHELF, [2, 7], [8, 7]);
put(walls, FIG, [9, 2]);
put(walls, 7, [2, 2]);

// --- the insurer's meeting room
put(walls, WINDOW, [21, 1], [26, 1]);
put(walls, LANDSCAPE, [24, 1]);
put(walls, INSURER, [23, 4]);
put(walls, 8, [24, 4]);
put(walls, CHAIR, [23, 5], [24, 5]);
put(walls, BINDER, [27, 3]);
put(walls, FIG, [27, 8]);
put(walls, 7, [20, 8]);

// --- archive
put(walls, CATALOGUE, [3, 11]);
put(walls, CATALOGUE, [2, 11]);
put(walls, MEMO, [9, 10]);
put(walls, ACCESS_PC, [8, 11]);
put(walls, CHAIR, [8, 12]);
put(walls, LEDGERS, [11, 16]);
put(walls, SHELF, [2, 14], [3, 14], [2, 15], [3, 15], [6, 15], [7, 15], [8, 15], [6, 16], [7, 16], [8, 16]);
put(walls, SHELF, [2, 18], [3, 18], [12, 11]);

// --- depot
put(walls, RACK, [16, 11], [17, 11], [18, 11], [19, 11], [20, 11]);
put(walls, RACK, [17, 15], [18, 15], [19, 15]);
put(walls, CRATE, [19, 18], [20, 18], [20, 17]);
put(walls, WRAPPED, [14, 18], [15, 18]);
put(walls, 52, [16, 18]);

// --- director's office
put(walls, PORTRAIT, [24, 10]);
put(walls, WINDOW, [26, 10]);
put(walls, SAFE, [27, 11]);
put(walls, DIRECTOR, [24, 12]);
put(walls, CHAIR, [24, 13]);
put(walls, 120, [23, 17]);
put(walls, 121, [25, 17]);
put(walls, FIG, [27, 18]);

const P = (name, type, x, y, w = 1, h = 2, props) => ({ name, type, x, y, w, h, props });
const objects = [
  P('spawn', 'spawn', 15, 4.5, 0, 0),
  P('exit', 'door', 14, 1, 2, 2, { doorTo: 'lobby' }),
  P('handbook', 'reference', 12, 3),
  ...[['stocktake', 4, 3], ['valuations', 8, 11], ['dates', 11, 16], ['twins', 18, 15], ['gaps', 3, 11], ['schedule', 23, 4], ['inspector', 27, 11]]
    .map(([n, x, y]) => P(n, 'puzzle', x, y, 1, 2, { puzzleId: n })),
  ...[['plaque', 17, 1], ['registrar-rule', 6, 1], ['it-memo', 9, 10], ['conditions', 27, 3]]
    .map(([n, x, y]) => P(n, 'clue', x, y, 1, 2, { clueId: n })),
];
console.log(writeMap({ root: ROOT, roomId: 'pandas-ledger', width: W, height: H, layers: { floor, decor, walls, above }, objects }));
