import { describe, expect, it } from 'vitest';
import { ROOMS } from './index';
import { DOORS, scenariosAt } from './doors';

describe('scenariosAt', () => {
  it('lists the rooms at the Python door easiest first, Quarantine before Market Day, The Weather Station Archive last', () => {
    expect(scenariosAt('python').flatMap((s) => (s.roomId ? [s.roomId] : []))).toEqual(['python-lab', 'pandas-market', 'python-debug', 'python-docs', 'pandas-ledger', 'pandas-weather']);
  });

  it('lists the rooms at the SQL door easiest first: The Blue Index, The Last Show, Night Train, Last Orders', () => {
    expect(scenariosAt('sql').map((s) => s.roomId)).toEqual(['sql-hotel', 'sql-cinema', 'sql-train', 'sql-metrics']);
  });

  it('lists the rooms at the neural networks door easiest first: The Night Post, The Varda Tablets', () => {
    expect(scenariosAt('neural').map((s) => s.roomId)).toEqual(['nn-post', 'nn-tablets']);
  });

  it('lists the rooms at the statistics door easiest first: The Rigged Fair, The Midnight Edition, The Chocolate Experiment, The Miracle Spa', () => {
    expect(scenariosAt('statistics').map((s) => s.roomId)).toEqual(['stats-fair', 'stats-press', 'stats-ab', 'stats-spa']);
  });

  it('lists the machine learning rooms at their door, easiest first', () => {
    expect(scenariosAt('ml').map((s) => s.roomId ?? s.title.en)).toEqual(['ml-seeds', 'ml-customs', 'ml-auction', 'ml-letters', 'ml-courier', 'ml-avalanche', 'ml-fraud', 'ml-loans']);
  });

  it('only orders rooms that exist at that door', () => {
    for (const door of DOORS) for (const id of door.order) expect(ROOMS[id]?.category).toBe(door.id);
  });
});
