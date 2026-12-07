import { describe, test, expect } from 'vitest';
import { isLeapYear } from './leap';

describe('isLeapYear', () => {
  test.each([
    [2024, true, 'a year divisible by 4'],
    [2023, false, 'a year not divisible by 4'],
    [1900, false, 'a century not divisible by 400'],
    [2000, true, 'a century divisible by 400'],
  ])('returns %s -> %s for %s', (year, expected) => {
    expect(isLeapYear(year)).toBe(expected);
  });

  test('checks the same leap-year cases repeatedly', () => {
    for (let repetition = 0; repetition < 50_000; repetition++) {
      expect(isLeapYear(2024)).toBe(true);
      expect(isLeapYear(2023)).toBe(false);
      expect(isLeapYear(1900)).toBe(false);
      expect(isLeapYear(2000)).toBe(true);
    }
  });
});
