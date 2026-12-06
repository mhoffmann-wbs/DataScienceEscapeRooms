import { grid, writeMap, REPO } from './mapkit.mjs';
const root = REPO;
const B = 1104;
const W = 28, H = 19;
// x: 0 L, 1 l (the exit at y 8-9), 2-8 entrance hall, 9 divider (openings at y 8-9 and 14-15), 10-25 east part, 26 r, 27 R
// east part: y 2-9 the service room (x 10-16) and the lantern room (x 18-25, divider x 17 with an opening at y 8-9),
//            y 10 wall, y 11 wall face, y 12-17 the keeper's office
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
// the divider between the entrance hall and the rest, with two openings
put(9, 1, '=');
fill(9, 2, 9, 17, '|');
for (const y of [8, 9, 14, 15]) put(9, y, '.');
put(9, 7, 'E'); put(9, 13, 'E');
// the wall between the service / lantern rooms and the office
fill(10, 10, 25, 10, '#');
fill(10, 11, 25, 11, '=');
// the divider between the service room and the lantern room
put(17, 1, '=');
fill(17, 2, 17, 9, '|');
put(17, 8, '.'); put(17, 9, '.'); put(17, 7, 'E');

// entrance hall: lifebuoy, oilskin coat, wall calendar, windows, the handbook, the spiral stair
put(3, 1, 'o'); put(5, 1, 'c'); put(7, 1, 'k');     // the wall calendar (clue calendar)
put(1, 5, 'W'); put(1, 12, 'W');
put(5, 5, 'H');                                     // the handbook lectern
put(7, 13, 's');                                    // the spiral stair
// service room: windows, the brass horn, the motor with its housing (and the note), the foghorn box
put(11, 1, 'w'); put(13, 1, 'w'); put(15, 1, 'h');
put(12, 4, 'M');                                    // the rotation motor (puzzle rotate)
put(13, 4, 'm');                                    // the motor housing with the sticky note (clue postit)
put(15, 7, 'F');                                    // the foghorn control box (puzzle foghorn)
// lantern room: windows, the weather station, the dark lens, the lantern panel, a hanging lantern
put(19, 1, 'w'); put(23, 1, 'w'); put(25, 1, 'q'); put(18, 1, 'q');
put(21, 1, 'D');                                    // the weather station display (puzzle weather)
put(22, 3, 'f'); put(23, 3, 'f');                   // the dark Fresnel lens
put(22, 6, 'P');                                    // the lantern panel (puzzle lantern)
// the keeper's office: coat, barometer, ship in a bottle, farewell card on a shelf (wall face y 11)
put(12, 11, 'y'); put(14, 11, 'b'); put(16, 11, 'u'); put(20, 11, 'o'); put(22, 11, 'a'); // farewell card (clue card)
put(11, 12, 'B');                                   // bunk
put(12, 15, 'C');                                   // Edvin's sea chest (puzzle archive)
put(15, 14, 'S');                                   // the keeper's register (puzzle register)
put(19, 12, 'Z'); put(20, 12, 'Z');                 // bookshelves
put(24, 13, 'T');                                   // the radio desk (clue radio)
put(24, 16, 'v');                                   // stove

const legend = {
  '#': 2, L: 112, R: 113, l: B + 1, r: B + 2, '=': B, '|': 142, E: 143,
  o: B + 25, c: B + 20, k: B + 16, W: B + 28, H: 77, s: B + 18, w: B + 7, h: B + 10, M: B + 8, m: B + 29, F: B + 9,
  D: B + 11, f: B + 26, P: B + 14, q: B + 27, y: B + 20, b: B + 21, u: B + 22, a: B + 17, B: B + 24, C: B + 12,
  S: B + 13, Z: B + 31, T: B + 15, v: B + 23,
};
const wallData = grid(rows.map((r) => r.join('')), legend);

const floor = [];
for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
  const stone = x <= 9 || (x <= 17 && y <= 9);
  let t = stone ? B + 5 : B + 3 + (((x * 7 + y * 13 + x * y) % 5) === 0 ? 1 : 0);
  if (x === 1 && (y === 8 || y === 9)) t = 1040; // the exit, a Cloud door in the left wall
  floor.push(t);
}
const decor = new Array(W * H).fill(null);
const dec = (x, y, t) => { decor[y * W + x] = t; };
dec(4, 8, B + 6); dec(4, 9, B + 6);                 // doormats by the exit
dec(11, 8, B + 19);                                 // coiled rope
dec(14, 14, B + 30);                                // the keeper's chair, by the register
dec(15, 15, B + 6);                                 // a rug where the register is used
dec(22, 8, B + 6);                                  // a rug in the lantern room
dec(20, 16, B + 19);

const P = (name, type, x, y, w = 1, h = 2, props) => ({ name, type, x, y, w, h, props });
const objects = [
  P('spawn', 'spawn', 4.5, 7.5, 0, 0),
  P('exit', 'door', 1, 8, 2, 2, { doorTo: 'lobby', facing: 'right' }),
  P('handbook', 'reference', 5, 5),
  ...[['rotate', 12, 4], ['foghorn', 15, 7], ['weather', 21, 1], ['archive', 12, 15], ['register', 15, 14], ['lantern', 22, 6]]
    .map(([n, x, y]) => P(n, 'puzzle', x, y, 1, 2, { puzzleId: n })),
  ...[['postit', 13, 4], ['calendar', 7, 1], ['card', 22, 11], ['radio', 24, 13]]
    .map(([n, x, y]) => P(n, 'clue', x, y, 1, 2, { clueId: n })),
];
console.log(writeMap({ root, roomId: 'linux-lighthouse', width: W, height: H, layers: { floor, decor, walls: wallData }, objects }));
