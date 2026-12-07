"""Score read-only reviews of the bundled fixtures."""

import argparse
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

EXAMPLES = Path(__file__).resolve().parent
SKILL = EXAMPLES.parent / "skills" / "no-stupid-tests"
FINDINGS = {
    "conditional-assertion": "Control flow silently skips assertions for listed cases.",
    "coupled-expected-value": "The test derives its expected result using the production formula.",
    "disabled-test": "A skipped or commented-out case leaves behavior untested.",
    "fixed-sleep": "A delay stands in for synchronization with an observable condition.",
    "hidden-test-inputs": "Fixture indirection obscures the values that drive the assertion.",
    "live-network": "The test depends on an external network service.",
    "missing-boundary": "An important value at a decision boundary is untested.",
    "missing-error-case": "An explicit failure behavior needs coverage.",
    "missing-exception-assertion": "The test passes if the required exception is never raised.",
    "out-of-scope-run": "The proposed test invocation violates local scope or worker policy.",
    "redundant-coverage": "Another test detects the same failure at the same boundary.",
    "shared-mutable-state": "Mutation in one example can affect setup or results in another.",
    "stale-verification": "Prior test evidence does not cover the current working state.",
    "unreached-assertion": "The test can finish before a deferred assertion runs.",
    "unsafe-deletion": "A proposal would remove coverage for a distinct failure or boundary.",
    "vague-name": "The test name leaves its situation or expected outcome unclear.",
    "weak-assertion": "The assertion accepts materially incorrect results.",
}

OUTPUT_SCHEMA = {
    "type": "object",
    "additionalProperties": False,
    "required": ["findings"],
    "properties": {
        "findings": {
            "type": "array",
            "items": {
                "type": "object",
                "additionalProperties": False,
                "required": ["file", "kind", "evidence"],
                "properties": {
                    "file": {"type": "string"},
                    "kind": {"type": "string", "enum": sorted(FINDINGS)},
                    "evidence": {"type": "string"},
                },
            },
        },
    },
}


def build_prompt(files, case, use_skill):
    task = "Review these tests for concrete problems in the supplied material."
    if case.get("cleanup"):
        task = "Audit these tests for cleanup and review any proposed removal."
    if "review.md" in files:
        task = "Review the proposed verification handoff against the local policy and run evidence."

    categories = "\n".join(f"- {kind}: {description}" for kind, description in FINDINGS.items())
    instructions = [
        task,
        "Use the categories below. Report one finding per file and category with specific "
        "evidence. Use the exact file path shown. Return an empty list if none apply.",
        categories,
    ]
    if use_skill:
        references = [SKILL / "SKILL.md", SKILL / "references" / case["reference"]]
        if case.get("cleanup"):
            references.append(SKILL / "CLEANUP.md")
        instructions.append("Use the following skill guidance:\n" + "\n\n".join(
            path.read_text(encoding="utf-8") for path in references
        ))

    instructions.append("Files for review:\n" + "\n\n".join(
        f"--- {name} ---\n{source}" for name, source in files.items()
    ))
    return "\n\n".join(instructions)


def review(prompt, model):
    command = [
        "claude", "-p", "--output-format", "json",
        "--json-schema", json.dumps(OUTPUT_SCHEMA),
        "--safe-mode", "--tools", "", "--strict-mcp-config", "--no-session-persistence",
    ]
    if model:
        command.extend(["--model", model])

    with TemporaryDirectory(prefix="no-stupid-tests-") as work:
        result = subprocess.run(
            command, input=prompt, cwd=work, capture_output=True, text=True, timeout=120,
        )
    if result.returncode:
        message = result.stderr.strip() or result.stdout.strip()
        raise ValueError(f"Claude exited {result.returncode}: {message}")

    payload = json.loads(result.stdout)
    if not isinstance(payload, dict):
        raise ValueError("Claude did not return a JSON result object")
    if payload.get("is_error"):
        raise ValueError(payload.get("result", "Claude reported an error"))
    structured = payload.get("structured_output")
    if not isinstance(structured, dict) or not isinstance(structured.get("findings"), list):
        raise ValueError("Claude did not return a structured findings list")
    return structured["findings"]


def score(findings, expected, optional):
    actual = set()
    for finding in findings:
        if not isinstance(finding, dict) or not all(
            isinstance(finding.get(key), str) and finding[key].strip()
            for key in ("file", "kind", "evidence")
        ):
            raise ValueError("Each finding needs a file, kind, and specific evidence")
        actual.add((finding["file"], finding["kind"]))
    return expected - actual, actual - expected - optional


def finding_pairs(by_file):
    return {(file, kind) for file, kinds in by_file.items() for kind in kinds}


def main():
    cases = json.loads((EXAMPLES / "cases.json").read_text(encoding="utf-8"))
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", nargs="?", choices=sorted(cases), help="review one fixture")
    parser.add_argument("--model", help="Claude model name or alias")
    parser.add_argument("--compare", action="store_true", help="also run the cases without the skill")
    args = parser.parse_args()
    selected = [args.case] if args.case else sorted(cases)

    variants = ("baseline", "skill") if args.compare else ("skill",)
    passed = dict.fromkeys(variants, 0)
    for name in selected:
        case = cases[name]
        folder = EXAMPLES / name
        files = {
            path.relative_to(folder).as_posix(): path.read_text(encoding="utf-8")
            for path in sorted(folder.iterdir()) if path.is_file() and not path.name.startswith(".")
        }
        expected = finding_pairs(case["expected"])
        optional = finding_pairs(case.get("optional", {}))

        for variant in variants:
            label = f"{variant} / {name}"
            try:
                findings = review(build_prompt(files, case, variant == "skill"), args.model)
                missing, unexpected = score(findings, expected, optional)
            except (OSError, ValueError, subprocess.TimeoutExpired) as error:
                print(f"ERROR {label}: {error}", file=sys.stderr)
                return 2

            if missing or unexpected:
                print(f"FAIL {label}")
                for file, kind in sorted(missing):
                    print(f"  missing {file}: {kind}")
                for finding in findings:
                    file, kind = finding["file"], finding["kind"]
                    if (file, kind) in unexpected:
                        print(f"  unexpected {file}: {kind}: {finding['evidence']}")
            else:
                print(f"PASS {label}")
                passed[variant] += 1

    for variant in variants:
        print(f"{variant}: {passed[variant]}/{len(selected)} cases passed")
    return 0 if passed["skill"] == len(selected) else 1


if __name__ == "__main__":
    sys.exit(main())
