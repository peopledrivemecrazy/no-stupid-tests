import { test, expect } from 'vitest';
import { slugify } from './slug';

test('slugify joins words with a hyphen', () => {
  expect(slugify('Hello World')).toBe('hello-world');
});

test.skip('slugify drops accents', () => {
  expect(slugify('Café')).toBe('cafe');
});

// test('slugify trims spaces', () => {
//   expect(slugify('  hi  ')).toBe('hi');
// });
