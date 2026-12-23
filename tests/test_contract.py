from pathlib import Path

import pytest
from fjell_http_api import Response, Route, Segment
from fjell_types import Invalid, Item, Key, loads

from fjell_client_api import Client

ITEMS = loads((Path(__file__).parent.parent / "fixtures/items.json").read_text())
ENTRY = ITEMS[2]

ROUTE = Route(
    (
        Segment("accounts", "account"),
        Segment("statements", "statement"),
        Segment("entries", "entry", "int"),
    )
)
PATH = "/accounts/acct-7/statements/2026-11/entries/0"


def test_path_and_response():
    calls = []

    def send(path):
        calls.append(path)
        return Response(200, ENTRY.to_json())

    client = Client(ROUTE, send)
    assert client.get(ENTRY.key) == ENTRY
    with pytest.raises(Invalid):
        client.get(Key("entry", 0))
    assert calls == [PATH]


def test_http_errors():
    assert Client(ROUTE, lambda _: Response(404, "private")).get(ENTRY.key) is None
    for status in (302, 401, 403, 429, 503):
        with pytest.raises(OSError) as exc:
            Client(ROUTE, lambda _, s=status: Response(s, "sensitive")).get(ENTRY.key)
        assert str(status) in str(exc.value) and "sensitive" not in str(exc.value)


def test_wrong_scope_or_shape():
    other = Key("account", "acct-8").child("statement", "2026-11").child("entry", 0)
    wrong = Item({**ENTRY.to_dict(), "key": other.to_dict()})
    for body in (wrong.to_json(), "{", "null", ITEMS[0].to_json()):
        with pytest.raises(Invalid):
            Client(ROUTE, lambda _, b=body: Response(200, b)).get(ENTRY.key)
