# JavaScript and TypeScript with Vitest or Jest

- **Select the actual runner.** Read package scripts and workspace configuration first. For direct invocations, pass the test file to `vitest run path/to/example.test.ts` or use `jest --runTestsByPath path/to/example.test.ts`. A Vite test, a Jest test, and a browser test may use different project configurations.
- **Make async assertions observable.** Await or return promise matchers such as `expect(load()).rejects.toThrow(...)`. For a callback, ensure the case fails if it never fires. Awaited work and waiting UI matchers make fixed sleeps unnecessary.
- **Limit clock and module effects.** Restore real timers and patched globals after the example. Check whether the fake timer controls promise-driven work before advancing it. A module-scoped mock or cached singleton can affect consumers loaded later, so reproduce suspected leakage with the affected neighbors.
- **Keep a UI boundary when it matters.** A function test can check validation logic. A UI integration test can catch broken event wiring. A browser spec can catch behavior that depends on a real browser API.
