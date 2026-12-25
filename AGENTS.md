# Using fjell-client-api 0.1.0a1 with an agent

A caller can construct a valid-looking but wrong URL when a parent contains punctuation or a local ID is zero. Centralize that translation.

**Read first.** Open [FJELL_AGENT.json](FJELL_AGENT.json) beside this file. Check `distribution` against the application before selecting `Client`. This source preview uses pinned Git revisions. Check the exact commit before relying on an API or feature.

Inject a function that records the outgoing path and returns a controlled response. Test absence, a mismatched key and a transport failure before using a real HTTP client.

**Skip it when appropriate.** An existing generated client which already enforces the same rules may need just a regression test.

**First test.** Make the response carry the key of a different account. Require rejection at the client boundary before state or cache changes.

Choose the [API references](agent/api.md), [integration guide](agent/use.md), [verification steps](agent/verify.md) or [task instructions](agent/SKILL.md). Use the source instructions only in a matching checkout. This guidance grants no access or permission to change a service.

---

## Working in the source repository

The following project notes apply to the source checkout. Some commands and links refer to tests or tools omitted from installed packages. Check the cited revision before comparing results.

# Fjell client-api for Python

Work in `src/fjell_client_api/__init__.py` and its tests. Keep changes within this component. Verify response identity. Leave authentication, host selection and secure transport to the caller.

Read [the playbooks](docs/playbooks.md) and the public API in [README.md](README.md).
Use Python 3.11+. Keep direct Fjell dependencies pinned to reviewed commits. Do not
introduce a dependency on the integration package or reach into a sibling working tree.
Exercise failure paths with synthetic data in a disposable environment. Keep credentials
and real customer data out of code, fixtures, logs and test output.

Add a failing regression for the smallest relevant input, implement the fix and run
the commands below. Report revisions, enabled features, backend versions, skipped
checks and residual risks. Publishing and deployments are separate tasks.

```sh
ruff check src tests
ruff format --check src tests
mypy src
python -m pytest --cov=fjell_client_api --cov-branch
python -m build
```
