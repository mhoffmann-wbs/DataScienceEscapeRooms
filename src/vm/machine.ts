import type { V86 } from 'v86';
import { Emitter } from '../lib/emitter';
import { VM_MEMORY_MB } from './config';
import { resizeScript, type MachineSpec } from './job';
import { VmRunner, syncClock, type RunResult } from './runner';

/** Where the build (or `npm run vm:build && npm run vm:state` in dev) puts the guest. */
export const VM_BASE = `${import.meta.env.BASE_URL}vm/`;

/** About what the first start downloads (state, wasm, v86), for the loading message. */
export const DOWNLOAD_MB = 14;

/** How much console output is kept for redrawing the terminal when a dialog reopens. */
const REPLAY_BYTES = 256 * 1024;

export type MachineStatus = { state: 'idle' } | { state: 'loading' } | { state: 'ready' } | { state: 'error'; message: string };

/**
 * The player's own Linux machine for one room: a v86 guest restored from the saved state, with the
 * room's setup applied. Every shell puzzle of the room works on it, so what the player did stays put
 * while they move between stations; `reset()` starts over. v86 is imported here on first start, so it
 * stays out of every bundle that never opens a shell puzzle.
 */
export class RoomMachine {
  readonly events = new Emitter<{ status: MachineStatus; output: Uint8Array; reset: void }>();
  status: MachineStatus = { state: 'idle' };
  private emulator: V86 | null = null;
  private size: { cols: number; rows: number } | null = null;
  private started: Promise<VmRunner> | null = null;
  private replay: Uint8Array[] = [];
  private replayBytes = 0;
  private pending: number[] = [];
  private frame = 0;
  private disposed = false;

  constructor(
    readonly roomId: string,
    private readonly spec: () => Promise<MachineSpec>,
  ) {}

  /** Starts the machine once; later calls return the same promise. A failed start is forgotten, so the next call retries. */
  start(): Promise<VmRunner> {
    this.started ??= this.boot();
    this.started.catch(() => (this.started = null));
    return this.started;
  }

  /** Everything the console printed so far (up to REPLAY_BYTES), to redraw a new terminal. */
  history(): Uint8Array[] {
    return this.replay;
  }

  /** Keys typed in the terminal. */
  send(data: string): void {
    this.emulator?.serial0_send(data);
  }

  /** The terminal's size in characters; applied now if the machine runs, else once it has started. */
  resize(cols: number, rows: number): void {
    if (this.size?.cols === cols && this.size.rows === rows) return;
    this.size = { cols, rows };
    if (this.status.state === 'ready') void this.started?.then((runner) => runner.run(resizeScript(cols, rows))).catch(() => {});
  }

  /** Runs a check script as root on the machine as it is. */
  async check(script: string): Promise<RunResult> {
    return (await this.start()).asRoot(script);
  }

  /** Restores the saved state and runs the room's setup again: everything the player changed is gone. */
  async reset(): Promise<void> {
    const runner = await this.start();
    this.setStatus({ state: 'loading' });
    this.replay = [];
    this.replayBytes = 0;
    this.events.emit('reset', undefined);
    try {
      await runner.reset();
      await runner.setup(await this.spec());
      if (this.size) await runner.run(resizeScript(this.size.cols, this.size.rows));
      this.setStatus({ state: 'ready' });
    } catch (e) {
      this.setStatus({ state: 'error', message: errorText(e) });
      throw e;
    }
  }

  dispose(): void {
    this.disposed = true;
    cancelAnimationFrame(this.frame);
    void this.emulator?.destroy();
    this.emulator = null;
    this.events.clear();
  }

  private async boot(): Promise<VmRunner> {
    this.setStatus({ state: 'loading' });
    try {
      const [{ V86: Emulator }, snapshot, spec] = await Promise.all([
        import('v86'),
        fetch(`${VM_BASE}state.bin.zst`).then((res) => {
          if (!res.ok) throw new Error(`state.bin.zst: HTTP ${res.status}`);
          return res.arrayBuffer();
        }),
        this.spec(),
      ]);
      if (this.disposed) throw new Error('machine closed');
      const emulator = new Emulator({
        wasm_path: `${VM_BASE}v86.wasm`,
        memory_size: VM_MEMORY_MB * 1024 * 1024,
        vga_memory_size: 2 * 1024 * 1024,
        initial_state: { buffer: snapshot },
        filesystem: { baseurl: `${VM_BASE}rootfs/` },
        uart1: true,
        autostart: true,
        disable_keyboard: true,
        disable_mouse: true,
        disable_speaker: true,
      });
      this.emulator = emulator;
      await new Promise<void>((resolve) => emulator.add_listener('emulator-started', () => resolve()));
      syncClock(emulator);
      // Bytes arrive one at a time; pass them on once per frame.
      emulator.add_listener('serial0-output-byte', (byte: number) => {
        this.pending.push(byte);
        if (!this.frame) this.frame = requestAnimationFrame(() => this.flush());
      });
      const runner = new VmRunner(emulator, snapshot);
      await runner.setup(spec);
      if (this.size) await runner.run(resizeScript(this.size.cols, this.size.rows));
      this.setStatus({ state: 'ready' });
      return runner;
    } catch (e) {
      this.setStatus({ state: 'error', message: errorText(e) });
      throw e;
    }
  }

  private flush(): void {
    this.frame = 0;
    const bytes = Uint8Array.from(this.pending);
    this.pending = [];
    this.replay.push(bytes);
    this.replayBytes += bytes.length;
    while (this.replayBytes > REPLAY_BYTES && this.replay.length > 1) this.replayBytes -= this.replay.shift()!.length;
    this.events.emit('output', bytes);
  }

  private setStatus(status: MachineStatus): void {
    this.status = status;
    this.events.emit('status', status);
  }
}

const errorText = (e: unknown) => (e instanceof Error ? e.message : String(e));

let current: RoomMachine | null = null;

/** The machine of the room the player is in, created (not started) on first use. */
export function roomMachine(roomId: string, spec: () => Promise<MachineSpec>): RoomMachine {
  if (current?.roomId !== roomId) {
    current?.dispose();
    current = new RoomMachine(roomId, spec);
  }
  return current;
}

/** Shuts the machine down when the player leaves the room. */
export function disposeRoomMachine(): void {
  current?.dispose();
  current = null;
}
