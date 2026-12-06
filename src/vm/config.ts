// Shared by the browser runtime and the Node scripts (build-state, hash-answer, the room tests).
// Ported from ../LE-010_prep's src/vm/config.ts.

/**
 * Guest RAM. The saved state holds all of it, but freed pages are zeroed and compress to almost
 * nothing. Must be above 64 MB: v86 loads the initrd at that address.
 */
export const VM_MEMORY_MB = 96;

/** The default user's bash prompt in the saved state (Debian's PS1) once colour codes are stripped. */
export const VM_PROMPT = 'guest@dser:~$ ';

/** Removes ANSI escape sequences (colours, cursor moves) from terminal output. */
export function stripAnsi(text: string): string {
  // eslint-disable-next-line no-control-regex
  return text.replace(/\x1b\[[0-9;?]*[A-Za-z]|\x1b\][^\x07]*\x07|\x1b[()][A-Z0-9]|\x1b[=>]/g, '');
}
