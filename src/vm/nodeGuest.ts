// Restores the saved guest in v86 (headless, in Node) the way the browser does (src/vm/machine.ts):
// the compressed state, files fetched from rootfs/ on demand, the clock synced. Used by
// hash-answer, the walkthrough script, the room tests and vm:smoke. Ported from ../LE-010_prep's
// scripts/vm/guest.ts.
//
// Node runs this module as-is: runtime imports carry their extension.
import { V86 } from 'v86';
import type { ShellEngine } from '../rooms/solutions.ts';
import { VM_MEMORY_MB } from './config.ts';
import { VmRunner, syncClock } from './runner.ts';

// Typed by hand: the app's tsconfig has no Node types, and this file only runs under Node.
const nodeProcess = (globalThis as unknown as { process: { cwd(): string; env: Record<string, string | undefined>; getBuiltinModule(id: string): unknown } }).process;
const fs = nodeProcess.getBuiltinModule('node:fs') as { existsSync(path: string): boolean; readFileSync(path: string): Uint8Array };

/** Where `npm run vm:build` and `npm run vm:state` put the guest. Tests and scripts run from the repo root. */
export const VM_DIR = `${nodeProcess.cwd()}/vendor/vm`;
const STATE = `${VM_DIR}/state.bin.zst`;

export const guestBuilt = () => fs.existsSync(STATE);

/** CI always builds the guest, so there a missing one is an error rather than a reason to skip. */
export const guestRequired = () => !!nodeProcess.env.CI;

export async function restoreGuest(): Promise<{ emulator: V86; runner: VmRunner }> {
  const bytes = fs.readFileSync(STATE);
  const snapshot = bytes.buffer.slice(bytes.byteOffset, bytes.byteOffset + bytes.byteLength) as ArrayBuffer;
  const emulator = new V86({
    wasm_path: `${VM_DIR}/v86.wasm`,
    memory_size: VM_MEMORY_MB * 1024 * 1024,
    vga_memory_size: 2 * 1024 * 1024,
    initial_state: { buffer: snapshot },
    filesystem: { baseurl: `${VM_DIR}/rootfs/` },
    uart1: true,
    autostart: true,
  });
  await new Promise<void>((resolve) => emulator.add_listener('emulator-started', () => resolve()));
  syncClock(emulator);
  return { emulator, runner: new VmRunner(emulator, snapshot) };
}

/**
 * The shell engine for reference solutions: every run gets a fresh machine with the room's setup.
 * `undefined` when no guest is built. Call `close()` when done, or Node keeps running.
 */
export async function nodeShell(): Promise<(ShellEngine & { close(): Promise<void> }) | undefined> {
  if (!guestBuilt()) return undefined;
  const { emulator, runner } = await restoreGuest();
  let fresh = true;
  return {
    async run(machine, solution, check) {
      if (!fresh) await runner.reset();
      fresh = false;
      await runner.setup(machine);
      const out = await runner.asUser(solution, machine.user);
      const checked = check === undefined ? undefined : await runner.asRoot(check);
      return { output: out.output, exit: out.exit, check: checked?.output };
    },
    close: () => emulator.destroy(),
  };
}
