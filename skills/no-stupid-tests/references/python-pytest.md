# Python with pytest

- **Select a node.** Use the repository runner with a file path or node ID such as `tests/test_orders.py::test_rejects_empty_order`. Quote parameterized node IDs in a shell. For an order issue, replay the same selection and any seed from the installed ordering plugin.
- **Enclose the operation that must raise.** Put just the failing call inside `pytest.raises` so setup errors cannot satisfy the assertion. Use `pytest.mark.parametrize` for independent named cases with explicit expected outcomes.
- **Check fixture lifetime.** A module- or session-scoped mutable fixture can leak state between tests. Use per-test state for mutations, `tmp_path` for files, and scoped `monkeypatch` for environment or attribute changes. When using xdist, check whether workers share the database or other external resources and respect the configured worker cap.
- **Drive async work to completion.** Use the project's async plugin and await the operation. When an assertion lives in a callback or task, also prove that it ran and surface exceptions from it.
