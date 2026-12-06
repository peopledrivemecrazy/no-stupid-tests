- The first test passes when parse_date raises nothing, because the try/except only checks inside
  the except branch. Use pytest.raises.
- In the second test the loop never runs, so the callback never fires and its assertion never
  runs. The test also never checks that results has an entry.
