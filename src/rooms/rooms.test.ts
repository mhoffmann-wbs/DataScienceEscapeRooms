// @vitest-environment node
import initSqlJs from 'sql.js';
import { afterAll, beforeAll, describe, expect, it } from 'vitest';
import { MAPS, ROOM_IDS } from '../game/maps';
import { parseMapObjects, tiledMapSchema } from '../game/tiled';
import { loadDataFile, loadModules, ROOMS } from './index';
import { nodePyodide } from '../runners/nodePython';
import { guestBuilt, guestRequired, nodeShell } from '../vm/nodeGuest';
import { moduleSetup } from '../runners/pythonCore';
import { canonicalSolution, lockCode, lockHash, solutionHash, type Engines, type ReferenceSolution } from './solutions';
import { LANGUAGES, renderWalkthrough, walkthroughPath, type SolvedPuzzle } from './walkthrough';

// Shell puzzles run in the Linux guest (npm run vm:build, npm run vm:state). Without it they are
// skipped locally; CI always builds it, so there a missing guest fails.
const WITH_SHELL = guestBuilt() || guestRequired();

// Reference solutions; every stored hash is re-derived from them.
const solutionFiles = import.meta.glob<Record<string, ReferenceSolution>>('../../content/rooms/*/solutions.json', { eager: true, import: 'default' });
const solutionsFor = (roomId: string) => solutionFiles[`../../content/rooms/${roomId}/solutions.json`];
const walkthroughs = import.meta.glob<string>('../../docs/walkthroughs/*.md', { eager: true, query: '?raw', import: 'default' });

describe('rooms', () => {
  it('every room folder has both a map and a manifest', () => {
    expect(Object.keys(ROOMS).sort()).toEqual([...ROOM_IDS].sort());
  });
});

describe.each(ROOM_IDS)('room %s', (roomId) => {
  const manifest = ROOMS[roomId]!;
  const objects = parseMapObjects(tiledMapSchema.parse(MAPS[roomId]));

  it('places every puzzle on the map exactly once, and nothing else', () => {
    expect(objects.puzzles.map((p) => p.puzzleId).sort()).toEqual(manifest.puzzles.map((p) => p.id).sort());
  });

  it('places every clue on the map exactly once, and nothing else', () => {
    expect(objects.clues.map((c) => c.clueId).sort()).toEqual(manifest.clues.map((c) => c.id).sort());
  });

  it('places the handbook on the map exactly once', () => {
    expect(objects.references).toHaveLength(1);
  });

  it('has every referenced data file', async () => {
    for (const p of manifest.puzzles) if (p.data) await expect(loadDataFile(roomId, p.data)).resolves.toBeTypeOf('string');
  });

  it('can reach the final puzzle (no requirement cycles)', () => {
    const solved = new Set<string>();
    let progress = true;
    while (progress) {
      progress = false;
      for (const p of manifest.puzzles)
        if (!solved.has(p.id) && [...p.requires, ...(p.lock ? [p.lock.from] : [])].every((r) => solved.has(r))) {
          solved.add(p.id);
          progress = true;
        }
    }
    expect(solved.size).toBe(manifest.puzzles.length);
  });

  it.each(manifest.puzzles.filter((p) => p.lock).map((p) => [p.id, p] as const))('%s opens its lock with the stored code', async (_, puzzle) => {
    const code = lockCode(puzzle, solutionsFor(roomId)!);
    expect(code, `no code for ${puzzle.id}#lock in solutions.json`).toBeDefined();
    expect(await lockHash(manifest, puzzle, code!)).toBe(puzzle.lock!.hash);
  });

  describe('reference solutions', () => {
    let engines: Engines;
    const shellRoom = !!manifest.machine;
    beforeAll(async () => {
      const readData = (f: string) => loadDataFile(roomId, f);
      const machine = manifest.machine && { ...manifest.machine, setup: await readData(manifest.machine.setup) };
      const shell = shellRoom && WITH_SHELL ? await nodeShell() : undefined;
      engines = { SQL: await initSqlJs(), py: await nodePyodide(manifest.packages), readData, modules: moduleSetup(await loadModules(manifest.modules)), shell, machine };
    }, 180_000);
    afterAll(async () => {
      await (engines?.shell as { close?: () => Promise<void> } | undefined)?.close?.();
    });

    it.skipIf(shellRoom && !WITH_SHELL).each(manifest.puzzles.map((p) => [p.id, p] as const))('%s matches its stored hash', async (_, puzzle) => {
      const solution = solutionsFor(roomId)![puzzle.id];
      expect(solution, `no reference solution for ${puzzle.id}`).toBeDefined();
      expect(await solutionHash(manifest, puzzle, solution!, engines)).toBe(puzzle.check.hash);
    }, 30_000);

    it.skipIf(shellRoom && !WITH_SHELL)('has an up-to-date walkthrough (run `npm run walkthrough` to regenerate)', async () => {
      const solved: Record<string, SolvedPuzzle> = {};
      for (const p of manifest.puzzles) {
        const solution = solutionsFor(roomId)![p.id]!;
        solved[p.id] = { solution, result: await canonicalSolution(p, solution, engines), lock: lockCode(p, solutionsFor(roomId)!) };
      }
      for (const lang of LANGUAGES) expect(walkthroughs[`../../${walkthroughPath(roomId, lang)}`]).toBe(renderWalkthrough(roomId, manifest, lang, solved));
    }, shellRoom ? 240_000 : 60_000); // runs every solution of the room; the neural network rooms train models in theirs, shell rooms take 6–20 s per puzzle in CI's emulated Linux
  });
});
