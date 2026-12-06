import { test, expect } from 'vitest';
import { discount } from './discount';

test('discount', () => {
  const totals = [50, 99, 150];
  for (const total of totals) {
    if (total > 100) {
      expect(discount(total)).toBe(total * 0.9);
    }
  }
});
