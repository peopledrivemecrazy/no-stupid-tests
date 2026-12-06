import { test, expect } from 'vitest';
import { order } from './fixtures';
import { orderTotal } from './total';

test('orderTotal sums the price of every item times its quantity', () => {
  expect(orderTotal(order)).toBe(45);
});
