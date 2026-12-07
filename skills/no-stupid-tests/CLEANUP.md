# Auditing and pruning tests

1. **Establish the scope.** Use the paths or behavior the user asked about. For an audit, return findings and proposed changes. Apply deletions when the user has asked to prune tests or implementation requires retiring coverage for intentionally removed behavior.
2. **Identify the failure each test detects.** Include the boundary, setup, edge cases, and side effects. A request spec can catch missing route wiring even when a unit spec proves the same domain rule. A skip or commented-out test can document a regression or an unfinished contract. Check its history or linked issue before proposing removal.
3. **Document why a deletion is safe.** Name the retained test and show that it detects the same failure at the relevant boundary, or cite evidence that the behavior was intentionally removed. Search results and similar test names alone are insufficient. Where feasible and permitted, run a targeted red check on the retained test. Keep coverage when the evidence is inconclusive.
4. **Verify the permitted scope.** After a deletion, run surviving tests in the affected files if allowed. Look for shared setup or order dependencies. Use a seed for a suspected ordering issue and compare measured durations for a claimed speedup when relevant. Follow the repository's rules on commands, scope, and workers.

Report what you kept, fixed, or propose to delete, along with the evidence and the checks actually run.
