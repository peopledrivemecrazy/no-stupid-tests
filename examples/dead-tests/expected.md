- The skipped accents test is dead, and it would fail today because slugify strips the accented
  letter instead of replacing it. Fix the code or delete the test.
- The commented-out trim test is dead. It would pass, so turn it back on.
