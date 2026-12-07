---
name: no-stupid-tests
description: Check whether a regression test detects the intended defect, diagnose flaky tests, or audit duplicate coverage. Prefer the repository's specialized test skill for routine test authoring.
---

# No stupid tests

## Choose what the test proves

- Name the caller, situation, and observable outcome. Look for a spec that would fail on the same defect at the same boundary. If the behavior is uncertain, check the change request, contracts, and surrounding code before deciding whether coverage is redundant.
- Choose the cheapest test that exercises the failure mechanism. A unit test can prove a rule. A request, database, or browser test can prove that the application actually enforces it at that boundary.
- Use explicit inputs and an independent expected result. Target relevant boundaries and recovery paths. With async code, make the test fail if the callback, promise, or assertion never executes. Use framework exception matchers so a missing exception fails.
- Keep the state that affects the outcome visible. Use per-example mutable state and scoped fakes for external dependencies. Use a fixed clock or seed when needed, and wait for observable state with a deadline when testing async behavior.

## Verify within repository policy

- Follow the repository's test entry point, allowed scope, and resource limits. Start with the affected example or files if permitted. Expand to related examples when allowed and needed to answer a specific question. Run the full suite or stress the environment only when the task and repository policy permit it.
- For a new regression test, run the allowed focused command with the defect present, confirm the intended assertion failed, then rerun it on the fix. If the fix is already in the working tree, use the pre-fix revision with the new test applied or reproduce the defect in an isolated copy. If the first approach fails, try the other permitted approach. If both are unavailable, report the specific blocker and mark the red check unverified. A load error, unrelated failure, or empty test selection provides no evidence about the assertion.
- Report what ran, including the command or CI job, target, and result. Include the seed and worker settings when relevant. Label earlier results as reused and link or identify the actual run. Reuse requires matching relevant code, test selection, and configuration. Check local changes before relying on a CI result from the same commit. If you lack matching evidence, run the permitted tests or report the verification gap.
- For a flake, preserve the failing seed, test selection, worker count, and relevant environment. Reproduce within those limits, narrow the trigger, and rerun the reproducer after the fix. Report attempts and failures. Treat retries, quarantine, and timeouts as separate mitigations with their own rationale.

## Choose a framework reference

Use the project's configured runner or wrapper. In a workspace with several runners, select the reference for the tests in scope.

- [Ruby and Rails with RSpec](references/ruby-rspec.md)
- [JavaScript and TypeScript with Vitest or Jest](references/javascript.md)
- [Python with pytest](references/python-pytest.md)

For an audit or pruning request, read [CLEANUP.md](CLEANUP.md).
