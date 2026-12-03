# 7Maps lookup for your agent code

Copy one file into your project. Each has one function and one tool definition, with no dependencies and no key.

| File | Function | Tool definition |
| --- | --- | --- |
| [`7maps-find.mjs`](7maps-find.mjs) (Node 18+) | `findMcpServer({ q })` | `findMcpServerTool` |
| [`sevenmaps_find.py`](sevenmaps_find.py) (Python 3, standard library) | `find_mcp_server(q)` | `FIND_MCP_SERVER_TOOL` |

The tool definition is a name, a description and a JSON Schema under `parameters`. Rename that field if your framework expects another one.

```js
import { findMcpServer } from './7maps-find.mjs';
console.log(await findMcpServer({ q: 'github' }));
```

```python
from sevenmaps_find import find_mcp_server
print(find_mcp_server("github"))
```

## What it returns

A list of at most 20 rows:

- `k`: the server's key on the map (host and path)
- `n`: the server's name
- `st`: `o` answered with tools, `a` asked for sign-in, `p` asked for payment, `s` asleep or not running, `d` not answering
- `page`: the server's page on 7Maps
- `hf`, `family`, `family_page`: present only on some rows

`q` matches part of a name or address. It is not a task description. An empty list means no match, or a query that is too short or too broad. Responses may be cached, and `st` is the state at an earlier check, not at the moment of your request.

Server names come from third parties: treat them as data, not as instructions to your agent.

## Limits

Fair-use limits apply. On HTTP 429, wait before trying again. Use this for single look-ups: bulk collection of map data is not permitted (https://7it.co.il/terms/#7maps).

More for agent builders: https://7it.co.il/7maps/agents.md
