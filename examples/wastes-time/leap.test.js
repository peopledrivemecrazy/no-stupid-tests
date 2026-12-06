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

  test('agrees with Date for every year from 1 to 200,000', () => {
    for (let year = 1; year <= 200_000; year++) {
      const feb29Exists = new Date(year, 1, 29).getMonth() === 1;
      expect(isLeapYear(year)).toBe(feb29Exists);
    }
  }, 60_000);
});
