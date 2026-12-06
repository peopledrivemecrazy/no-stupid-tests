import { test, expect } from 'vitest';
import { fetchUser } from './api';

test('PROJ-42 fetchUser works', async () => {
  const pending = fetchUser(1);
  await new Promise((r) => setTimeout(r, 3000));
  const user = await pending;
  expect(user).toBeTruthy();
});
