# no-stupid-tests

An agent skill for designing and reviewing tests, diagnosing flaky failures, and auditing redundant
coverage. It asks agents to verify within the project's test policy and show the evidence behind
claims of a pass or a safe deletion.

The main skill covers decisions that apply across frameworks. It links to focused guidance for
Ruby and Rails with RSpec, JavaScript and TypeScript with Vitest or Jest, and Python with pytest.

## Install a reviewed revision

Review a full commit SHA in this repository, then copy the skill directory from that revision into
the project where you want to use it. For example, from a project using `.agents/skills/`:

```sh
git clone https://github.com/peopledrivemecrazy/no-stupid-tests.git ../no-stupid-tests
git -C ../no-stupid-tests checkout --detach REVIEWED_COMMIT_SHA
mkdir -p .agents/skills
cp -R ../no-stupid-tests/skills/no-stupid-tests .agents/skills/
```

Replace `REVIEWED_COMMIT_SHA` with the full SHA you reviewed. Commit the copied files, record the
source SHA in the commit message, and review updates as ordinary project diffs. For a project using
Claude Code's native skill directory, use `.claude/skills/`.
The repository also includes Claude Code plugin metadata for loading a reviewed local checkout.
The plugin version identifies a release. Use the reviewed commit SHA to pin the installed contents.

## Use

Ask for the behavior you want verified, the flake you want diagnosed, or the files you want
audited. An audit returns evidence and proposed changes. A request to prune tests can apply
deletions when the evidence supports them.

## Evaluate changes

The eval needs Python 3 and an authenticated Claude Code CLI. Both variants see the same bundled
fixture. The skill variant also sees the skill guidance. Reviewers receive neither category labels
nor per-fixture answers. A separate model call labels individual findings by index for scoring
against [cases.json](examples/cases.json). It cannot write new findings. Review scores still depend
on classification, so read them separately from the executable test-design scores.

Test design tasks ask for named cases with ordered calls and expected outcomes. The harness runs
them against bundled broken and fixed implementations. Passing requires an assertion failure on the
broken code and a clean run on the fix. The stateful quote task also requires the cases to catch
four hidden regressions, covering cache keys, rounding, and discount precedence. Claude runs with
tools disabled and supplies data to the harness. This evaluates test design independently of agent
tool use and skill discovery.

```sh
examples/run.sh
examples/run.sh ruby-request-control
examples/run.sh write-limit-regression write-quote-regression --compare --model MODEL_ID
```

A missing required finding or an unexpected category and file pair fails the skill run. The answer
key lists acceptable secondary findings separately. The evaluator reports those when present, and
they earn no credit toward the required findings. Unknown fixture names, invocation errors, and
malformed responses also exit nonzero. With `--compare`, each case runs three times per variant by
default. Without it, the default is one attempt. The skill score controls the exit status.
Use the same model ID when comparing revisions.

To add framework support, link a focused reference from the skill and include a fixture that
exercises its failure mode. Keep fixtures self-contained in this repository and add the expected
findings to `examples/cases.json`.

### Baseline comparison

Measured on December 7, 2026 with Claude Code 2.1.337 and `claude-sonnet-4-6`, three attempts per
fixture and variant. Reproduce with `examples/run.sh --compare --model claude-sonnet-4-6`.

| Passes | Baseline | With skill |
| --- | ---: | ---: |
| Review fixtures with exact rubric matches | 16/30 | 19/30 |
| Limit boundary smoke case | 3/3 | 3/3 |
| Stateful quote with four hidden regressions | 3/3 | 2/3 |

Exact review passes include file attribution and classifier judgments. For example, a reviewer
correctly identified that deleting the request spec would lose coverage, but received a miss for
citing the spec instead of the audit proposal. For test design, both variants caught the reported
defects in every attempt. The failing skill attempt missed the hidden rounding regression. These
results show more exact review matches in this sample and no improvement in executable test design.

## License

MIT. See [LICENSE](LICENSE).
