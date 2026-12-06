---
name: no-stupid-tests
description: Rules for tests that earn their place. Use when writing, changing or reviewing tests, fixing a flaky or failing test, or cleaning up a test suite.
---

# No stupid tests

A test earns its place when it goes red on a real bug and stays green otherwise. Every rule here
serves that. It holds for any language and any test framework.

## Before you write a test

1. **Name the behaviour.** One sentence: what a caller does and what they get back. If no user or
   caller depends on it, the test is not needed. Stop here.
2. **Search for an existing test of it.** Grep for the function, the route, the error message. If
   one exists, extend it or leave it alone. Two tests of one behaviour is a duplicate.
3. **Pick the cheapest level that proves it.** A plain function call beats starting a process, and
   a process beats a browser.
4. **Reuse a pass that already ran.** If the same tests already passed on the same code, in this
   session or in CI on this commit, that result stands. Run again only after something changed.

## Writing it

**Real assertions.**
- Call the code the way its callers do, through its public entry point.
- Assert the result against a literal expected value. "Did not throw", "is truthy", "is defined",
  "length above zero" and "the mock was called" are not assertions about behaviour.
- Read every snapshot you commit. A snapshot too big to read is a test nobody checks.
- Every assertion runs. Await every async call and every expected rejection. An assertion inside a
  callback counts only if the test also proves the callback fired. Expect an error with the
  framework's own "throws" or "rejects" check, never a try/catch that passes when nothing is
  thrown.

**Straight-line tests.** A test reads top to bottom: set up, act, check. Loops and ifs that decide
what gets checked can skip the check without anyone noticing. For many cases, use the framework's
table of cases, one named case per row.

**Small, explicit test data.** Build the data inside the test, with only the fields the behaviour
depends on, so a reader sees why the expected value is what it is. A small builder with defaults
is fine. A large shared fixture hides which value matters and couples every test that uses it.

**Failure paths count.** For each behaviour, test what goes wrong as well as what goes right: bad
input, the edge values (empty, zero, one, the limit, one past the limit), and the exact error a
caller gets back.

**Scope.**
- Test your own code. The language, the framework and your libraries are tested by their authors.
- Test behaviour, not private internals or call order, so a refactor that keeps behaviour keeps
  the tests green.
- Run the code. A test that reads source text and looks for a string tests nothing.
- One behaviour per test.

**Names say what the test proves.** A name states the situation and the expected outcome, so the
failure line alone tells a reader what broke: "rejects a token that expired an hour ago",
"returns an empty list when the user has no orders", "retries once after a 503 and returns the
second response". The surrounding group names the thing under test ("login", "order history").
Read the full name aloud: it should be a true sentence about the code. A vague name ("works",
"handles errors", "edge case", "happy path", "test 2", a bare function name, a ticket number)
means the behaviour was never pinned down. Go back to naming the behaviour, then name the test
after it.

**Fakes at the boundary only.** Fake what crosses out of your process: network, clock, disk,
randomness, third-party services. The code under test runs for real. A test whose assertions only
touch fakes is testing the fakes.

**Deterministic by construction.**
- Wait on the condition, not the clock. Await the promise or event, or poll for the state with a
  deadline. A short poll interval inside a loop is fine. A fixed sleep to "let it settle" is a
  guess about speed, and a guess fails on a slow machine.
- Time logic runs on a fake clock with a fixed date.
- Take every timeout from the product. If the code allows 20 seconds, the test imports that same
  constant and adds margin. A guessed number is either too tight (flaky) or hides a hang.
- A test's own time limit covers every wait the test makes. Start its deadline when the test
  starts, and end it before the limit, so a slow step fails with its own message instead of a bare
  timeout. If the waits add up to too much, make the test cheaper (fewer steps, independent setup
  run in parallel) rather than raising the limit.
- Read child process output by whole line or whole message, never the first chunk.
- Fix random seeds. Set timezone and locale. Ask the OS for a free port (port 0). Use a fresh temp
  directory per test.

**Isolated.** Each test builds its own state and cleans it up. It passes alone, in any order, and in
parallel with the rest. Reading cannot prove this, so run it: the suite in random order with a
fixed seed (for example `vitest --sequence.shuffle`, `jest --randomize`, `pytest -p randomly`,
`go test -shuffle=on`), and each changed test on its own. A test that passes only in file order
depends on state another test left behind.

**Green the honest way.** Make a failing test pass by fixing the code, or by fixing the test only
when the test itself is wrong. These are hard guardrails, because each one hides a real failure:
never loosen an assertion, add skip or only, add a retry, raise a timeout before you know why it
is slow, accept a snapshot diff unread, or change the expected value to match buggy output.

**Worth its run time.** A test's cost is the seconds it adds to every run, forever. Spend them
only where they buy confidence a cheaper test cannot:
- Prove a rule with its edge values, not by brute force. Thousands of near-identical cases prove
  no more than a few chosen ones. A property-based test with a fixed seed and a modest run count
  is the cheap way to search widely.
- Pay for expensive setup (a database, a server, a browser, a big file) once per file or suite,
  not once per test, and only when the behaviour needs it.
- When a slow test proves only what a fast test already proves, delete the slow one.

**Every bug fix gets one test** that is red before the fix and green after.

**Coverage is a side effect.** A test written only to raise a percentage is noise.

## The red check

Every new or changed test must go **red** when the code breaks. Break the code under test on
purpose (return a wrong value, delete the line that does the work), run the test, and watch it
fail with a message that names the problem. Then restore the code and watch it pass. A test that
stays green on broken code is stupid: strengthen the assertion or delete the test.

To run the red check across a whole suite, use a mutation testing tool. It breaks the code in many
small ways and reports which breaks no test caught: Stryker (JavaScript, TypeScript, C#), mutmut
(Python), PIT (Java), cargo-mutants (Rust), go-mutesting (Go).

## A flaky test

A flake is a bug in the test or the code, found by chance. Fix the cause.

1. **Reproduce it.** Run the test many times in a loop, alone and with the full suite, and under CPU
   load (for example one busy process per core). Record how often it fails.
2. **Find why.** The usual causes: a fixed sleep, a timeout tighter than the product's, shared state
   between tests, order dependence, a partial read, a real network call, the current date, an
   unseeded random value, a fixed port. Compare durations across recent CI runs before blaming
   the machine.
3. **Fix the cause** with the rules above.
4. **Prove it.** The same loop that reproduced it now passes every run.

Rerunning CI, adding a retry or quarantining the test are not fixes. If the test cannot be made
deterministic and covers nothing another test does not, delete it under the cleanup rules.

## Done

Every new or changed test passed the red check, and the full suite is green. Report, per test, the
behaviour it covers and what the red check showed.

## Cleaning up a suite

When asked to clean up, audit or prune tests, read [CLEANUP.md](CLEANUP.md) and follow it.
