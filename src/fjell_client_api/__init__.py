"""A synchronous checked reader around an injected GET transport."""

from collections.abc import Callable

from fjell_http_api import Response, Route
from fjell_types import Item, Key
from fjell_validation import validate_result


class Client:
    def __init__(self, route: Route, send: Callable[[str], Response]):
        self._route, self._send = route, send

    def get(self, key: Key) -> Item | None:
        response = self._send(self._route.path(key))
        if response.status == 404:
            return None
        if response.status != 200:
            raise OSError(f"GET failed ({response.status})")
        item = Item.from_json(response.body)
        validate_result(key, item)
        return item
