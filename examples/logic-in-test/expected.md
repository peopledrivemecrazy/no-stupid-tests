- The loop and the if mean only 150 is ever checked. 50 and 99 are silently skipped.
- The expected value is computed with the same formula as the code, so it cannot catch a wrong
  formula. Use literal values.
- The boundary at exactly 100 is missed because the test uses > where the code uses >=.
- The name "discount" says nothing. Use a table of named cases, one per row.
