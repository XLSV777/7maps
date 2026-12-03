"""Look up MCP servers on 7Maps by name or address. Standard library only, no key."""

import json
from urllib.parse import urlencode
from urllib.request import Request, urlopen

FIND_MCP_SERVER_TOOL = {
    "name": "find_mcp_server",
    "description": (
        "Look up MCP servers on 7Maps by part of a name or address. Returns at most 20 rows "
        "with the status seen at an earlier check. Not a task search."
    ),
    "parameters": {
        "type": "object",
        "properties": {
            "q": {
                "type": "string",
                "minLength": 3,
                "description": "Part of a server's name or address, at least 3 characters.",
            }
        },
        "required": ["q"],
        "additionalProperties": False,
    },
}


def find_mcp_server(q, headers=None, timeout=10):
    """Return the list of matching rows. Raises urllib.error.HTTPError on a refused request."""
    url = "https://7it.co.il/api/maps?" + urlencode({"a": "find", "q": q})
    with urlopen(Request(url, headers=headers or {}), timeout=timeout) as res:
        return json.load(res)["results"]
