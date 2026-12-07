---
name: no-stupid-tests
description: Design and review tests for regressions, missing assertions, flakiness, or redundant coverage. Use when writing or changing tests, diagnosing a flaky test, or auditing tests for cleanup.
---

# No stupid tests

## Choose what the test proves

- Name the caller, situation, and observable outcome. Look for a spec that would fail on the same defect at the same boundary. If the behavior is uncertain, check the change request, contracts, and surrounding code before deciding whether coverage is redundant.
- Choose the cheapest test that exercises the failure mechanism. A unit test can prove a rule. A request, database, or browser test can prove that the application actually enforces it at that boundary.
- Use explicit inputs and an independent expected result. Target relevant boundaries and recovery paths. With async code, make the test fail if the callback, promise, or assertion never executes. Use framework exception matchers so a missing exception fails.
- Keep the state that affects the outcome visible. Use per-example mutable state and scoped fakes for external dependencies. Use a fixed clock or seed when needed, and wait for observable state with a deadline when testing async behavior.

## Verify within repository policy

- Follow the repository's test entry point, allowed scope, and resource limits. Start with the affected example or files if permitted. Expand to related examples when allowed and needed to answer a specific question. Run the full suite or stress the environment only when the task and repository policy permit it.
- For a new regression test, capture the intended assertion failing against the defect and passing after the fix. When the defect is already fixed, use a small, reversible mutation in a disposable environment if feasible. A load error or unrelated failure provides no evidence about the assertion. Report any check you could not perform.
- Report what ran, including the command or CI job, target, and result. Include the seed and worker settings when relevant. Label earlier results as reused and link or identify the actual run. Reuse requires matching relevant code, test selection, and configuration. Check local changes before relying on a CI result from the same commit. If you lack matching evidence, run the permitted tests or report the verification gap.
- For a flake, preserve the failing seed, test selection, worker count, and relevant environment. Reproduce within those limits, narrow the trigger, and rerun the reproducer after the fix. Report attempts and failures. Treat retries, quarantine, and timeouts as separate mitigations with their own rationale.

## Choose a framework reference

Use the project's configured runner or wrapper. In a workspace with several runners, select the reference for the tests in scope.

- [Ruby and Rails with RSpec](references/ruby-rspec.md)
- [JavaScript and TypeScript with Vitest or Jest](references/javascript.md)
- [Python with pytest](references/python-pytest.md)

For an audit or pruning request, read [CLEANUP.md](CLEANUP.md).
