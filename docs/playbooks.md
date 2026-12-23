# Fjell client-api for Python playbooks

## Change the component

1. Send a request for entry zero and check the root-first path against the fixture.
2. Return HTTP 404 and then a transient failure with a synthetic sensitive body.
   Check the difference between absence and an error. The body must stay out of errors.
3. Respond with a valid record for another account, then with malformed JSON.
   Both must fail before any value can be cached.
4. Confirm that wrong key types never reach the transport callback.

## Verify in isolation

Use a clean checkout with Python 3.11+ and Git. The following commands exercise this package.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -e '.[dev]'
python -m pytest
ruff check src tests
ruff format --check src tests
mypy src
python -m pytest --cov=fjell_client_api --cov-branch
python -m build
```

## Check downstream compatibility

Pin the new commit in a disposable checkout of the [Python integration repository](https://github.com/fjellgrunn/python).
Update each intervening dependent in order so all callers use one copy of each typed contract.
Re-run the account and storage exercises and compare the output with the
[shared fixture](https://github.com/fjellgrunn/graph-api/blob/main/fixtures/items.json).
Read the [cross-language playbook](https://getfjell.com/agents.html#exchange) before
changing identity, wire data or ordering. Preserve the last known working references
until downstream verification finishes. Restore those references if it fails.
