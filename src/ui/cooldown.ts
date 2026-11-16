import { useEffect, useState } from 'react';

// A wait after repeated wrong guesses at a typed answer, tick boxes or a code lock, so trying every
// combination of a few options takes minutes while a typo costs nothing. Kept per player and per
// page load: it only has to make guessing slower than thinking, not impossible.

/** Seconds to wait after the `wrong`-th wrong guess in a row: two free tries, then 5, 10, 20 and 30 seconds. */
export function cooldownSeconds(wrong: number): number {
  if (wrong <= 2) return 0;
  return [5, 10, 20][wrong - 3] ?? 30;
}

const guesses = new Map<string, { wrong: number; until: number }>();

/** Records a guess at `key` (e.g. `<roomId>/<puzzleId>#lock`); a right one resets its count. */
export function recordGuess(key: string, ok: boolean, now = Date.now()): void {
  if (ok) {
    guesses.delete(key);
    return;
  }
  const wrong = (guesses.get(key)?.wrong ?? 0) + 1;
  guesses.set(key, { wrong, until: now + cooldownSeconds(wrong) * 1000 });
}

/** Whole seconds still to wait before the next guess at `key`. */
export function secondsLeft(key: string, now = Date.now()): number {
  const until = guesses.get(key)?.until ?? 0;
  return Math.max(0, Math.ceil((until - now) / 1000));
}

/** Seconds still to wait at `key`, counting down once a second; call `guessed` after each guess. */
export function useCooldown(key: string): { wait: number; guessed: (ok: boolean) => void } {
  const [wait, setWait] = useState(() => secondsLeft(key));
  useEffect(() => {
    if (wait <= 0) return;
    const id = setTimeout(() => setWait(secondsLeft(key)), 1000 - (Date.now() % 1000));
    return () => clearTimeout(id);
  }, [key, wait]);
  return {
    wait,
    guessed: (ok) => {
      recordGuess(key, ok);
      setWait(secondsLeft(key));
    },
  };
}
