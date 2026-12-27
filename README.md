# fjell-client-api · Python

Read an Item through a supplied GET transport and verify the complete key in the response. The host handles connection, authentication and timeouts.

[Source preview 0.1.0a1](https://github.com/fjellgrunn/python-client-api/tree/62aed8f16879e490c31690ef43a61b5baca04846) · [Tests](tests) · [Integration checks](docs/playbooks.md)

## Read a contained record

Start with a key for account `A` and entry `0`. Send the request along the root-first route. Verify both the returned ID type and its parent locations. Treat an absent record, a wrong key and a transport failure as separate outcomes.

**Public API** · `Client`

## Install in an application

Use Python 3.11 or later with Git. Run this in a virtual environment.

```sh
python -m pip install 'fjell-client-api @ git+https://github.com/fjellgrunn/python-client-api@62aed8f16879e490c31690ef43a61b5baca04846'
```

[API reference](https://getfjell.com/client-api.html?language=python) · [Diagram](https://getfjell.com/diagrams.html?language=python#flow-client-api) · [Dependencies](https://getfjell.com/architecture.html?language=python#part-client-api)

## Implementation details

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
- Related libraries · [types](https://github.com/fjellgrunn/python-types) · [core](https://github.com/fjellgrunn/python-core) · [http-api](https://github.com/fjellgrunn/python-http-api) · [validation](https://github.com/fjellgrunn/python-validation)
- The [component guide](https://getfjell.com/client-api.html) compares roles across languages. The [Python integration repository](https://github.com/fjellgrunn/python) assembles the components.
- Use the checkout with Git available. Source dependencies, when present, use reviewed Git revisions. This preview has no package-registry release.

[Agent instructions](AGENTS.md) · [Playbooks](docs/playbooks.md) · [Implementation status](https://getfjell.com/languages.html#row-client-api)
