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

The eval needs Python 3 and an authenticated Claude Code CLI. Both variants review the same bundled
fixture without seeing the problem categories or per-fixture answers. A separate model call maps
the review to categories for scoring against [cases.json](examples/cases.json). The mapping can
vary with the model, so the score measures findings in the rubric.

The test-design fixture asks for named inputs and expected outcomes. The harness runs those cases
against bundled broken and fixed implementations. Passing requires an assertion failure on the
broken code and a clean run on the fix. Claude runs with tools disabled and supplies data to the
harness. This measures test design and does not exercise agent tool use or skill discovery.

```sh
examples/run.sh
examples/run.sh ruby-request-control
examples/run.sh write-limit-regression --compare --repeat 2 --model MODEL_ID
```

A missing required finding or an unlisted finding fails the skill run. The answer key can allow
optional findings when a fixture supports multiple valid reviews. Unknown fixture names,
invocation errors, and malformed responses also exit nonzero. The comparison runs the same task
and fixture with and without the skill guidance and reports both scores. The skill score controls
the exit status. Use the same model ID when comparing revisions and repeat runs to account for
variation in model output.

To add framework support, link a focused reference from the skill and include a fixture that
exercises its failure mode. Keep fixtures self-contained in this repository and add the expected
findings to `examples/cases.json`.

## License

MIT. See [LICENSE](LICENSE).
