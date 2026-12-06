# no-stupid-tests

An agent skill that stops coding agents from writing tests that are not needed, duplicated, weak or
flaky, and cleans up the ones that already exist. It works with any language and any test framework.

What it makes the agent do:

- name the behaviour first, and skip the test if nothing depends on it
- search for an existing test before writing a new one
- reuse a test run that already passed on the same code
- name each test after the situation and the outcome it proves, never "works" or a ticket number
- assert real results against exact values, through the code's public entry point
- make sure every assertion actually runs: no missing await, no try/catch that passes on nothing
- keep tests straight-line with small data built inside the test
- test the failure paths and edge values, not only the success path
- fake only the outside world: network, clock, disk, randomness, third parties
- wait on conditions instead of sleeping, and take timeouts from the product
- keep every test isolated and deterministic
- prove each test goes red when the code breaks
- fix flaky tests at the cause, never by retrying or rerunning
- delete tests that waste run time proving what a faster test already proves
- clean up a suite: keep, fix or delete each test, with a reason, without losing coverage, and
  revive or delete skipped and commented-out tests

## Install

### Any agent, with [skills.sh](https://skills.sh)

```
npx skills add peopledrivemecrazy/no-stupid-tests
```

Add `-g` to install it for every project instead of just the current one.

### Claude Code plugin

```
/plugin marketplace add peopledrivemecrazy/no-stupid-tests
/plugin install no-stupid-tests@no-stupid-tests
```

### Any agent that reads skill folders

Copy `skills/no-stupid-tests` into your agent's skill folder:

| Agent | Personal | Per project |
| --- | --- | --- |
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |
| Cursor | `~/.cursor/skills/` | `.cursor/skills/` |
| Codex, OpenCode and others | `~/.agents/skills/` | `.agents/skills/` |

```
git clone https://github.com/peopledrivemecrazy/no-stupid-tests
cp -R no-stupid-tests/skills/no-stupid-tests ~/.claude/skills/
```

## Use

The agent picks the skill up on its own when it writes, changes or reviews tests, or fixes a flaky
one. To clean up an existing suite, ask it to "clean up the tests in `<folder>`" or to "find the
stupid tests".

## Checking the skill still works

`examples/` holds small bad tests, each next to the code it covers and an `expected.md` listing
what the skill should catch. After changing the skill, run them and compare:

```
examples/run.sh                     # every example
examples/run.sh logic-in-test       # one example
```

It runs Claude Code with this folder loaded as a plugin and prints the expected findings above
what the agent found.

## License

MIT. See [LICENSE](LICENSE).
