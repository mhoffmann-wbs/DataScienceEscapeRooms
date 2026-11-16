import { describe, expect, it } from 'vitest';
import { cooldownSeconds, recordGuess, secondsLeft } from './cooldown';
import { choicesAnswer, isChoicesAnswer } from '../rooms/answers';

describe('cooldown', () => {
  it('gives two free tries, then waits longer up to 30 seconds', () => {
    expect([1, 2, 3, 4, 5, 6, 20].map(cooldownSeconds)).toEqual([0, 0, 5, 10, 20, 30, 30]);
  });

  it('counts wrong guesses per key and resets on a right one', () => {
    const t = 1_000_000;
    for (let i = 0; i < 3; i++) recordGuess('room/a', false, t);
    expect(secondsLeft('room/a', t)).toBe(5);
    expect(secondsLeft('room/a', t + 4_200)).toBe(1);
    expect(secondsLeft('room/b', t)).toBe(0);
    recordGuess('room/a', false, t);
    expect(secondsLeft('room/a', t)).toBe(10);
    recordGuess('room/a', true, t);
    expect(secondsLeft('room/a', t)).toBe(0);
    recordGuess('room/a', false, t);
    expect(secondsLeft('room/a', t)).toBe(0);
  });
});

describe('tick-box answers', () => {
  it('are the ticked numbers, 1-based and ascending', () => {
    expect(choicesAnswer([4, 1, 3])).toBe('245');
    expect(choicesAnswer([0])).toBe('1');
  });

  it('are validated against the number of choices', () => {
    expect(isChoicesAnswer('245', 6)).toBe(true);
    expect(isChoicesAnswer('247', 6)).toBe(false);
    expect(isChoicesAnswer('425', 6)).toBe(false);
    expect(isChoicesAnswer('225', 6)).toBe(false);
    expect(isChoicesAnswer('', 6)).toBe(false);
  });
});
