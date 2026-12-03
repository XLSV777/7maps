// Look up MCP servers on 7Maps by name or address. No dependencies, no key (Node 18+).

export const findMcpServerTool = {
  name: 'find_mcp_server',
  description:
    'Look up MCP servers on 7Maps by part of a name or address. Returns at most 20 rows with the status seen at an earlier check. Not a task search.',
  parameters: {
    type: 'object',
    properties: {
      q: { type: 'string', minLength: 3, description: "Part of a server's name or address, at least 3 characters." },
    },
    required: ['q'],
    additionalProperties: false,
  },
};

export async function findMcpServer({ q }, { headers = {}, timeoutMs = 10000 } = {}) {
  const url = new URL('https://7it.co.il/api/maps');
  url.search = new URLSearchParams({ a: 'find', q }).toString();
  const res = await fetch(url, { headers, signal: AbortSignal.timeout(timeoutMs) });
  if (!res.ok) throw new Error(`7Maps find: HTTP ${res.status}`);
  const { results } = await res.json();
  return results;
}
