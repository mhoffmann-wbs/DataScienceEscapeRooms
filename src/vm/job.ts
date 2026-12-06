// The scripts that run in the guest as root over dser-init's control channel (scripts/vm/dser-init),
// shared by the browser (src/vm/machine.ts) and the Node tooling (src/vm/nodeGuest.ts), so both run
// exactly the same thing. Ported from ../LE-010_prep's src/vm/job.ts.
//
// Node runs this module as-is: no browser APIs, and runtime imports carry their extension.
import { stripAnsi } from './config.ts';

/** Seconds a setup, check or reference solution may run before the guest kills it. */
export const JOB_TIMEOUT_S = 20;

/** Exit status of a setup that failed, so runners can tell it from a command's own. */
export const SETUP_FAILED = 125;

/** A room's machine (manifest `machine`), with its setup script read from the room's data/ folder. */
export interface MachineSpec {
  /** Bash run as root on a fresh machine: the room's files, users, groups and processes. */
  setup: string;
  /** Who the terminal logs in as; created if the setup didn't. */
  user: string;
  hostname: string;
}

/** UTF-8 safe base64, in Node and the browser. */
export function toBase64(text: string): string {
  let binary = '';
  for (const byte of new TextEncoder().encode(text)) binary += String.fromCharCode(byte);
  return btoa(binary);
}

export function fromBase64(b64: string): string {
  return new TextDecoder().decode(Uint8Array.from(atob(b64), (c) => c.charCodeAt(0)));
}

/** Single-quotes a string for bash. */
export const shellQuote = (s: string) => `'${s.replace(/'/g, `'\\''`)}'`;

/** Lines that write `text` to `path` (mode 644) without any quoting trouble. */
const writeFile = (path: string, text: string) => [`base64 -d > ${path} <<'DSER_EOF'`, toBase64(text), 'DSER_EOF', `chmod 644 ${path}`];

const home = (user: string) => (user === 'root' ? '/root' : `/home/${user}`);

/**
 * Prepares a fresh machine for a room: renames it, creates the login user, runs the room's setup
 * (with `set -e`, so a failing line stops it), then restarts the console's login as that user.
 */
export function setupScript({ setup, user, hostname }: MachineSpec): string {
  return [
    '# dser-setup',
    // dser-init reads jobs with umask 077 (so players can't read them); rooms expect the usual one.
    'umask 022',
    `hostname ${hostname} && echo ${hostname} > /etc/hostname`,
    `printf '127.0.0.1\\tlocalhost\\n127.0.1.1\\t%s\\n' ${hostname} > /etc/hosts`,
    `id -u ${user} > /dev/null 2>&1 || useradd -m -s /bin/bash ${user}`,
    ...writeFile('/run/dser-setup', setup),
    `(cd /root && bash -e /run/dser-setup) || { echo "dser: setup failed with status $?"; exit ${SETUP_FAILED}; }`,
    `echo ${user} > /run/dser-user`,
    // The console's shell belongs to the previous user; dser-init logs the new one in. Wait for
    // their shell, so a resize that follows reaches it.
    'pkill -KILL -t ttyS0 || true',
    `for i in $(seq 50); do pgrep -u ${user} -t ttyS0 bash > /dev/null && break; sleep 0.1; done`,
  ].join('\n');
}

/** Sets the console's size; the kernel tells the program in front (bash, nano, less) with SIGWINCH. */
export const resizeScript = (cols: number, rows: number) => `stty -F /dev/ttyS0 cols ${Math.round(cols)} rows ${Math.round(rows)}`;

/**
 * Runs `command` as `user` in their home directory, the way the terminal would: a login shell
 * (so ~/.profile sets PATH), under a pseudo-terminal 80 columns wide, with stderr mixed in.
 */
export function userScript(command: string, user: string, timeoutS = JOB_TIMEOUT_S): string {
  const h = home(user);
  return [
    '# dser-user',
    ...writeFile('/run/dser-cmd', command),
    `cd ${h}`,
    [
      `runuser -u ${user} -- env -i HOME=${h} USER=${user} LOGNAME=${user} SHELL=/bin/bash LANG=en_US.UTF-8 TERM=xterm-256color`,
      // timeout kills the command's whole process group and exits with 124.
      `script -qec 'stty cols 80 rows 24; umask 022; exec timeout -k 1 ${timeoutS} bash -l /run/dser-cmd' /dev/null < /dev/null`,
    ].join(' '),
  ].join('\n');
}

/** Runs a check script as root in /root, without a terminal. */
export function rootScript(script: string, timeoutS = JOB_TIMEOUT_S): string {
  return ['# dser-root', 'umask 022', ...writeFile('/run/dser-check', script), 'cd /root', `timeout -k 1 ${timeoutS} bash /run/dser-check`].join('\n');
}

/** What a run printed, as the player reads it: no colours, no carriage returns, no final newline. */
export function cleanOutput(raw: string): string {
  return stripAnsi(raw).replace(/\r\n/g, '\n').replace(/\r/g, '').replace(/\n$/, '');
}

/** The canonical form of a check's output, which gets hashed: trailing spaces and blank lines don't count. */
export function canonicalOutput(output: string): string {
  return output
    .split('\n')
    .map((line) => line.trimEnd())
    .join('\n')
    .replace(/\n+$/, '')
    .replace(/^\n+/, '');
}
