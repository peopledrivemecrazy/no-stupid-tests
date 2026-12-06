# Cleaning up a test suite

Goal: every test left in the suite earns its place under the rules in [SKILL.md](SKILL.md), and no
real behaviour loses its coverage.

## Steps

1. **List the tests in scope and time them.** The whole suite, or the files the user named. Count
   them, and record each test's duration with the runner's own report (for example
   `pytest --durations=0`, `vitest --reporter=verbose`, `jest --verbose`, `go test -v`). Note the
   total run time.
   Then run the suite twice in random order with two different seeds. Every test that fails only
   when shuffled has an isolation bug: it gets a fix verdict.
2. **Give every test a verdict:** keep, fix or delete, with one line naming the rule behind it.
   - **Delete** a test that duplicates another (keep the stronger one), cannot go red (run the red
     check when unsure), tests the language, a library, a fake or source text, covers code
     nothing calls any more, is flaky with its behaviour already covered elsewhere, or wastes
     time: a slow test whose behaviour a faster test already proves.
   - **Start with the slowest tests.** For each, name what it proves that no faster test does.
     If nothing, delete it. If something, make it cheaper: fewer cases, shared setup, a lower
     level.
   - **Fix** a test that covers a real behaviour but has a vague name, a weak assertion, an
     assertion that may never run, logic that decides what gets checked, a large shared fixture,
     a fixed sleep, a guessed timeout, shared state, or a real network call. A vague name gets
     renamed to the situation and outcome the test actually asserts.
   - **Skipped and commented-out tests** are dead. Fix one so it runs and passes, or delete it.
     A skip with a reason and a linked issue may stay, and the report lists it.
   - **Keep** the rest.
3. **Account for every deletion.** Name the test that still covers its behaviour, or say why it was
   never a behaviour anyone depends on. A deletion with neither is a fix instead.
4. **Apply in small batches.** Run the full suite after each batch. It stays green. Deleting a
   test can break its neighbours: another test in the file may have leaned on its setup, its
   imports or the state it left. Run what is left of each file on its own after a deletion.
5. **Run the red check on every fixed test.** On a large suite, a mutation testing tool (see the
   red check in [SKILL.md](SKILL.md)) finds the tests that catch nothing.

## Done

Every test in scope has a verdict, every deletion is accounted for, every fixed test passed the red
check, and the suite is green. Report a table: test, verdict, rule, and where a deleted test's
behaviour is still covered. End with the counts: kept, fixed, deleted, and the suite's run time
before and after.
