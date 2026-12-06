// Runs scripts (src/vm/job.ts) in a v86 guest over dser-init's root control channel on the second
// serial port, one at a time. Used by the room machine in the browser and by the Node tooling.
// Ported from ../LE-010_prep's src/vm/runner.ts; unlike there, nothing resets on its own: the
// machine keeps what the player did until `reset()`.
//
// Node runs this module as-is: no browser APIs, and runtime imports carry their extension.
import type { V86 } from 'v86';
import { JOB_TIMEOUT_S, SETUP_FAILED, cleanOutput, fromBase64, rootScript, setupScript, toBase64, userScript, type MachineSpec } from './job.ts';

export interface RunResult {
  /** What the script printed, cleaned with cleanOutput(). */
  output: string;
  exit: number;
}

export class RunError extends Error {
  readonly reason: 'timeout' | 'setup';

  constructor(reason: 'timeout' | 'setup', message: string) {
    super(message);
    this.reason = reason;
  }
}

/** A restored snapshot keeps the clock of the moment it was saved; dser-init sets it. */
export function syncClock(emulator: V86) {
  sendLine(emulator, `clock ${Math.floor(Date.now() / 1000)}`);
}

function sendLine(emulator: V86, line: string) {
  emulator.serial_send_bytes(1, new TextEncoder().encode(`${line}\n`));
}

export class VmRunner {
  private queue: Promise<unknown> = Promise.resolve();
  private line = '';
  private readonly pending = new Map<string, (r: RunResult) => void>();
  private nextId = 1;
  // Plain fields: Node's type stripping (the scripts) has no parameter properties.
  private readonly emulator: V86;
  private readonly snapshot: ArrayBuffer;
  private readonly timeoutMs: number;

  /**
   * @param snapshot the saved state (zstd-compressed is fine) that `reset()` restores
   * @param timeoutMs how long a script may take before the run is given up
   */
  constructor(emulator: V86, snapshot: ArrayBuffer, { timeoutMs = (JOB_TIMEOUT_S + 10) * 1000 }: { timeoutMs?: number } = {}) {
    this.emulator = emulator;
    this.snapshot = snapshot;
    this.timeoutMs = timeoutMs;
    emulator.add_listener('serial1-output-byte', (byte: number) => this.receive(byte));
  }

  /** Queues a script that runs as root; resolves with its output, or rejects with a RunError on timeout. */
  run(script: string): Promise<RunResult> {
    return this.enqueue(() => this.exec(script));
  }

  /** Restores the saved state: a fresh machine, as after `startVm()`. */
  reset(): Promise<void> {
    return this.enqueue(async () => {
      await this.emulator.restore_state(this.snapshot);
      syncClock(this.emulator);
    });
  }

  /** Runs a room's setup; rejects with a RunError('setup') when it fails. */
  async setup(machine: MachineSpec): Promise<void> {
    const result = await this.run(setupScript(machine));
    if (result.exit === SETUP_FAILED) throw new RunError('setup', result.output);
  }

  /** Runs `command` as the given user, as if typed in their terminal. */
  asUser(command: string, user: string): Promise<RunResult> {
    return this.run(userScript(command, user));
  }

  /** Runs a check script as root. */
  asRoot(script: string): Promise<RunResult> {
    return this.run(rootScript(script));
  }

  private enqueue<T>(task: () => Promise<T>): Promise<T> {
    const result = this.queue.then(task);
    this.queue = result.catch(() => {});
    return result;
  }

  private async exec(script: string): Promise<RunResult> {
    const id = String(this.nextId++);
    let timer: ReturnType<typeof setTimeout> | undefined;
    try {
      return await Promise.race([
        new Promise<RunResult>((resolve) => {
          this.pending.set(id, resolve);
          sendLine(this.emulator, `job ${id} ${toBase64(script)}`);
        }),
        new Promise<never>((_, reject) => {
          timer = setTimeout(() => reject(new RunError('timeout', `no answer after ${this.timeoutMs / 1000} s`)), this.timeoutMs);
        }),
      ]);
    } finally {
      clearTimeout(timer);
      this.pending.delete(id);
    }
  }

  private receive(byte: number) {
    if (byte !== 0x0a) {
      this.line += String.fromCharCode(byte);
      return;
    }
    const m = /^dser-done (\S+) (\d+) ?(\S*)\r?$/.exec(this.line);
    this.line = '';
    if (m) this.pending.get(m[1]!)?.({ exit: Number(m[2]), output: cleanOutput(fromBase64(m[3]!)) });
  }
}
