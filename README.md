[![Fjell Client API · Python. Item operations over HTTP.](https://raw.githubusercontent.com/fjellgrunn/.github/852d51c72c2be6148576036a765d66b113c54f45/art/python-client-api.jpg)](https://getfjell.com/client-api.html?language=python)

[Field guide](https://getfjell.com/client-api.html?language=python) · [Diagram](https://getfjell.com/diagrams.html?language=python#flow-client-api) · [Connections](https://getfjell.com/architecture.html?language=python#part-client-api) · [Playbook](https://github.com/fjellgrunn/python-client-api/blob/62aed8f16879e490c31690ef43a61b5baca04846/docs/playbooks.md) · [For agents](https://getfjell.com/agents.html)

# Fjell client-api for Python

> Call an Item service from a client. Trace the full key into the request and make sure a failed write cannot be mistaken for success.

**Source preview · Python 3.11+ · Apache-2.0**

A small scoped GET client that verifies the full key on every successful response.

Build a client from a registered Route and a transport callback. The callback
must issue an authenticated GET against an approved origin with appropriate deadlines,
body limits and redirect handling. A 404 becomes absence. Unexpected status codes
propagate as errors without the response body. Successful replies must carry the requested
identity. Treat a projected reply as a read-only view.

## Try this checkout

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -e '.[dev]'
python -m pytest
```

Use `Client(route, send).get(key)`. A transport can also be an in-process
`Endpoint.get` from [the router](https://github.com/fjellgrunn/python-router).

## Component boundary

- Python distribution `fjell-client-api` exposes `fjell_client_api`. See the [implementation](src/fjell_client_api/__init__.py) and [contract tests](tests).
- Related Fjell dependencies in this language — [types](https://github.com/fjellgrunn/python-types) · [core](https://github.com/fjellgrunn/python-core) · [http-api](https://github.com/fjellgrunn/python-http-api) · [validation](https://github.com/fjellgrunn/python-validation)
- The [component guide](https://getfjell.com/client-api.html) compares roles across languages. The [Python integration repository](https://github.com/fjellgrunn/python) assembles the components.
- Use the checkout with Git available. Source dependencies, when present, use reviewed Git revisions. This preview has no package-registry release.

[Agent instructions](AGENTS.md) · [Playbooks](docs/playbooks.md) · [Implementation status](https://getfjell.com/languages.html#row-client-api)
