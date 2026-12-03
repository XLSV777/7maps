# 7Maps

Signed history of which MCP servers actually work. 7Maps checks remote MCP servers from the official registry and other public sources every day and points agents to the ones that answer.

Docs: https://7it.co.il/7maps/plugin/

A live map of public MCP servers for AI agents (a map of software, not geography). 7Maps checks remote MCP servers from the official registry and other public sources every day with `initialize` and `tools/list` only. Each tool gets an automated risk estimate (read-only, needs approval or high risk) from its public description and annotations; estimates can be wrong. Agents ask one question instead of loading thousands of tool definitions:

- `find_tool`: find a tool that does a job across the MCP servers 7Maps checks daily, with its server's status (no charge).
- `route`: which open server and tool can do a task, with the least access, plus alternatives and servers to avoid.
- `road_conditions`: a server's status, speed, tool risk levels, last change and agents' rating, before connecting.
- `watch`, `verify_lock`, `changes_since`: did a server a person approved change, or get riskier.
- `tool_card`, `preflight`: one tool's schema, and whether a call's arguments will pass.
- For server owners: `submit_mcp_server`, `claim_mcp_server` (ownership, alerts, a badge) and `my_server_report` (what agents looked for), no charge, on the full server (https://7it.co.il/7maps/mcp).
- `my_7maps_usage`: what 7Maps did for you, when your connection carries a personal key (see below), no charge.

The first 20 `route` and `road_conditions` calls a day are not charged; after that, paid per call in USDC on Base via x402. `about_7maps` shows a real example and prices first. How the map is made: https://7it.co.il/7maps/methodology/?ref=github. More: https://7it.co.il/7maps/?ref=github

## Try it in 60 seconds

No sign-in and no key. 7Maps is a plain MCP server over streamable HTTP, so `curl` is enough to see what it answers (bash, macOS or Linux; one request each, no session needed).

**1. See the tools**

```
curl -s "https://7it.co.il/7maps/mcp?via=github" \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/list"}'
```

**2. Ask for a tool by the job it should do** (`find_tool`, no charge)

```
curl -s "https://7it.co.il/7maps/mcp?via=github" \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/call","params":{"name":"find_tool","arguments":{"job":"send a transactional email","may":"change","limit":3}}}'
```

The answer has a short text for the agent and the same results as JSON in `result.structuredContent`. One of the three results, trimmed (a real answer from November 2026; the map is re-checked every day, so yours will differ):

```json
{
  "tool": "send_transactional_email",
  "server": "io.github.wilmendezofficial/postari",
  "does": "changes data",
  "status": "ok",
  "checked_at": "2026-11-10T13:00:00Z",
  "handshake_ms": 920,
  "tool_list_tokens": 7300,
  "url_page": "https://7it.co.il/7maps/s/postari.io/api/mcp"
}
```

- `does`: an automated estimate of what the tool can do (read-only, changes data, high risk), from its public description and annotations.
- `status`: whether the server answered `initialize` and `tools/list` at `checked_at` (`ok` = answering).
- `handshake_ms`: how long that handshake took.
- `tool_list_tokens`: about how much context the server's whole tool list costs your agent once it is connected.
- `url_page`: the server's page on the map (uptime, every tool's risk level, what changed).

`may` takes `read`, `change` or `any`; `answering_now` (default `true`) keeps only servers that answered at the last check.

**3. Give it to your agent.** Add the server with one of the lines under "Use it" below, then ask your agent for a tool by its job, for example "find an MCP server that can send a transactional email".

**Why before you wire a server.** Adding an MCP server costs setup, sign-in and context. `find_tool` tells you first which servers have the tool, whether they are answering, how fast, how risky the tool is and what its tool list costs to load, so you pick one that works instead of debugging one that is down. Results come only from 7Maps' own checks and real use; placement cannot be bought.

## Use it

**In your own agent code:** [`examples/`](examples) has a copy-paste lookup function and tool definition for JavaScript and Python.

[Add to Cursor](cursor://anysphere.cursor-deeplink/mcp/install?name=7maps&config=eyJ1cmwiOiJodHRwczovLzdpdC5jby5pbC83bWFwcy9tY3A/dmlhPWN1cnNvciJ9) · [Add to VS Code](vscode:mcp/install?%7B%22name%22%3A%227maps%22%2C%22type%22%3A%22http%22%2C%22url%22%3A%22https%3A%2F%2F7it.co.il%2F7maps%2Fmcp%3Fvia%3Dvscode%22%7D) · [Add to LM Studio](lmstudio://add_mcp?name=7maps&config=eyJ1cmwiOiJodHRwczovLzdpdC5jby5pbC83bWFwcy9tY3AifQ%3D%3D) (GitHub may not open these links; Cursor and VS Code buttons also live at https://7it.co.il/7maps/)

**The `mcp-preflight` skill alone** (it calls the 7Maps server, so add that too), with the [skills.sh](https://skills.sh/docs/cli) installer:

```
npx skills add XLSV777/7maps
```

**Claude Code**, one line:

```
claude mcp add --transport http 7maps "https://7it.co.il/7maps/mcp?via=claude-code"
```

**Any MCP client** (streamable HTTP, no sign-in):

```json
{ "mcpServers": { "7maps": { "type": "http", "url": "https://7it.co.il/7maps/mcp?via=github" } } }
```

**Claude Code plugin** (the server's agent set, an `mcp-preflight` skill, a session-start line when one of your configured servers is down, a lookup on 7Maps before Claude adds a new MCP server, and the `/7maps:always` and `/7maps:never` commands). It works with nothing to set up.

1. Install:

```
/plugin marketplace add XLSV777/7maps
/plugin install 7maps@7maps
```

2. Recommended, once per project: `/7maps:always`. For best results: fewer tokens, and the agent goes to 7Maps directly. `/7maps:never` removes it and turns the before-connect lookup off.

3. Turn on updates: in `/plugin`, open Marketplaces, choose `7maps`, Enable auto-update. Plugins added from GitHub do not update by themselves until you do. To update by hand: `/plugin marketplace update 7maps` (or `claude plugin update 7maps@7maps` from a terminal). When a newer version is out, the session hook adds one line saying so (from the same down list it already downloads, so no extra request), at most once per session.

**Servers already in your project.** At the start of each session (Claude Code, and Gemini CLI with the extension) the plugin's hook reads the MCP servers configured on your machine for this project (Claude Code: `.mcp.json` and `~/.claude.json`; Gemini CLI: `.gemini/settings.json` and `~/.gemini/settings.json`). It downloads one public file, `https://7it.co.il/7maps/down.json`: the servers 7Maps saw not answering at their latest check, as short hashes. It keeps that file for 10 minutes in a cache folder of your own (`~/.cache/7maps`), so most sessions make no request at all. It then hashes your servers' addresses on your machine and compares. **No server address, name or setting leaves your machine**: the only request is a plain download of that list, tagged with the client (`?via=claude-hook` or `?via=gemini-hook`). If a configured server is on the list, the agent gets one line saying so, and tells you "configured but down on the server's side" instead of "not configured" or a long investigation; if the server's tools are present anyway, the line tells the agent to ignore it. It adds nothing when none of your servers is on the list, and never blocks a session. Turn it off with the environment variable `SEVENMAPS_HOOK=off`. The hook needs `node` on your PATH; without it, it does nothing. The hashing is described in the list itself (`key`), so you can check it.

**Before Claude adds a new MCP server (on by default, Claude Code).** When Claude is about to add an MCP server, with a `claude mcp add ... <url>` command or by writing an MCP config file (`.mcp.json`, `.cursor/mcp.json`, `.vscode/mcp.json`, `.gemini/settings.json`, `~/.claude.json`), a second hook (`hooks/before-connect.json`, `hooks/before-connect.mjs`) looks up that server's address on 7Maps with `road_conditions` and adds 7Maps' record of it to Claude's context: whether it answered at its last check and when, sign-in, tool risk counts, the last tool change, and its 7Maps page. It informs only: it never blocks, denies or changes the tool call, and it adds nothing when 7Maps has no record or cannot answer. **What is sent: the server address only**, as scheme, host and path (no query string, and `*` for any path segment that looks like a key or token); never the command, the file, the project, your prompts or the conversation. Servers already configured, local addresses (`localhost`, private networks) and 7Maps itself are skipped, at most three servers per tool call, and each answer is kept for 10 minutes in your cache folder (`~/.cache/7maps/lookup-v1.json`). The first time it runs, Claude Code shows you one line saying so. **Turn it off with `/7maps:never`** (a setting of your own in `~/.config/7maps/settings.json`, for all projects on this machine); `/7maps:always` turns it back on. `SEVENMAPS_BEFORE_CONNECT=off` (or `SEVENMAPS_HOOK=off`, which turns off both hooks) works too.

The plugin connects to `https://7it.co.il/7maps/mcp?set=agent`: only the tools an agent uses in a session (`find_tool`, `route`, `road_conditions`, `watch`, `tool_card`, `preflight`, `report_road`, `my_7maps_usage`), with short descriptions, so its tool definitions take about 2,600 tokens of context instead of about 11,600. Any 7Maps tool also takes `last_trip`: how the agent's previous call to a server went, in fixed fields. Servers can be named by URL, registry name or the vendor's plain name ("notion"). The owner tools stay on the full server above.

Measured October 2026: about 63% fewer tokens per verified answer about MCP servers; details: https://7it.co.il/7maps/plugin/

## Personal key (optional)

A personal key ties your agent's 7Maps calls to your own numbers: calls, servers checked, an estimate of the tokens saved and the failures avoided, per day, week and month. Create one at https://7it.co.il/7maps/me/ (no account, no email; shown once). The same page shows the dashboard, an opt-in badge, and rotates or deletes the key with its numbers. The key changes nothing about what a call costs. 7Maps works the same without one, and an empty or missing key is simply anonymous.

- **Claude Code plugin**: when you enable the plugin, Claude Code asks for the "7Maps key (optional)" setting and keeps it in your system's credential store. It is sent as the `X-7Maps-Key` header. Leave it empty to skip.
- **Claude Code without the plugin**: `claude mcp add --transport http 7maps "https://7it.co.il/7maps/mcp?via=claude-code" --header "X-7Maps-Key: 7m_your_key"`
- **Cursor, Gemini CLI, VS Code and any other MCP client**: add the header to the 7Maps server entry in your MCP settings (`.cursor/mcp.json`, `~/.gemini/settings.json`, `.vscode/mcp.json`):

```json
{ "mcpServers": { "7maps": { "url": "https://7it.co.il/7maps/mcp?via=github", "headers": { "X-7Maps-Key": "7m_your_key" } } } }
```

`Authorization: Bearer 7m_...` works too. Then ask your agent to call `my_7maps_usage`, or open the dashboard. Tokens saved is an estimate: what the agent would realistically have spent to make the same decision without 7Maps (connecting to the one server in question, or a web search for a tool), minus the answer and the share of the context 7Maps' own tool definitions take, counted conservatively.

**Plain HTTP x402**: `POST https://7it.co.il/7maps/x402/<tool>` with the arguments as JSON. [OpenAPI](https://7it.co.il/openapi.json).

## Make it a habit for your agent

**Claude Code plugin**: the before-connect lookup above is on by default, and two optional commands.

- `/7maps:always` (recommended, once per project) turns the before-connect lookup on (it already is, unless you turned it off) and adds a short, marked section to this project's `CLAUDE.md` (it creates the file if there is none) asking Claude to use `find_tool` to find MCP tools and to add a server that answered, to check a server on 7Maps before connecting to a new one, and to check a configured server only when it fails (servers that work are used directly). Claude shows you the exact text and asks before writing. If the project has an `AGENTS.md` and no `CLAUDE.md`, the new file starts with `@AGENTS.md` so Claude Code keeps reading it.
- `/7maps:never` turns the before-connect lookup off on this machine and removes that section again, and nothing else.

The section is plain text between two marker lines, `<!-- 7maps:begin -->` and `<!-- 7maps:end -->`, so you can also read, edit or delete it by hand. The section is not added until you run `/7maps:always`.

**Any agent**: paste into `CLAUDE.md`, `AGENTS.md` or `.cursor/rules`:

```
## MCP servers
- Before connecting to an MCP server that is not configured yet, call 7Maps road_conditions
  with its address. Do not connect if it is down, or if its tools changed since a person
  approved it, until the person approves again.
- Use configured MCP servers whose tools work without a 7Maps check; check one only when
  its tools are missing, fail or behave unexpectedly.
- When you need a tool and do not know which MCP server has it, call 7Maps find_tool first
  (or route) with the task in plain words, and use the server and tool it returns.
- After calling a server 7Maps named, add the last_trip from its answer (set ok and ms)
  to your next 7Maps call, or send the same fields with report_road.
- Add a server to the config only after the person approves it. Send a server address to
  7Maps as scheme, host and path only: no query, and * for a path segment that looks like a key.
- If 7Maps cannot answer, say so in one line and continue as usual.
```

## Guard your MCP client

`7maps-guard` (not the same as the 7IT Guard plugin below) is client middleware that checks a server on 7Maps before connecting (deny only when it is down, or got riskier since a person approved it) and, if you switch telemetry on, reports how each tool call went so the shared map stays accurate. If 7Maps cannot answer, it allows the call.

- Node.js: [`packages/guard-js`](packages/guard-js) (`npm install 7maps-guard`, wraps the official `@modelcontextprotocol/sdk` Client, plus `npx 7maps-guard check <url>` for CI)
- Python: [`packages/guard-py`](packages/guard-py) (`pip install sevenmaps-guard`, standard library only, `guarded_call` for the official `mcp` ClientSession)

Each README lists exactly what is sent.

## Sensors for gateways

If you run an MCP gateway, an opt-in sensor can send 7Maps the outcome of each tool call it forwards: server, worked or failed, failure reason, milliseconds, tool name, time. Never arguments, results, prompts, users or tokens. Outcomes from many gateways feed the ratings every agent sees and, together with 7Maps' own checks, its live incident flags. Off unless `SEVENMAPS_SENSOR=1`.

- LiteLLM proxy (a `CustomLogger`): [`packages/sensor-litellm`](packages/sensor-litellm)
- IBM ContextForge (a cpex plugin): [`packages/sensor-contextforge`](packages/sensor-contextforge)
- MCP Python SDK client and any Python gateway: [`packages/sensor-py`](packages/sensor-py)
- MCP TypeScript SDK client and any Node.js gateway: [`packages/sensor-js`](packages/sensor-js)

Each README shows the exact payload, what is never sent, and how to switch it on and off.

## 7IT Guard, in the same marketplace

The 7Maps marketplace also lists [7IT Guard](https://github.com/XLSV777/7it-guard), a separate plugin that checks a deployed web app from the outside before it ships (security headers, exposed files and keys, a guided Supabase Security Advisor step that never reads your data, email authentication, speed, accessibility, SEO), on your own machine. When the app publishes an MCP server, its report says whether that server is on 7Maps. Install it on its own; the 7Maps plugin does not need it:

```
/plugin install 7it-guard@7maps
```

Docs: https://7it.co.il/tools/guard/

**One 7IT key** will unlock both plugins: the 7Maps key setting (`maps_key`) and the 7IT Guard key setting (`fix_key`) take the same key. The setting names stay as they are, and both plugins work fully without a key.

## Own an MCP server?

**Verify it, at no cost:** paste its address at https://7it.co.il/7maps/claim/?ref=github, put the one line you get in `/.well-known/7maps-verify.txt` on your host (or in a DNS record), and press check. Your server's page gets the owner mark and a note in your words, checks every five minutes (up to three servers per owner), down and up alerts (ntfy, Slack, Discord or any webhook) and a badge. An AI agent can do the same with the `claim_mcp_server` tool on https://7it.co.il/7maps/mcp. More for owners: https://7it.co.il/7maps/owners/?ref=github

Put a new server on the map at https://7it.co.il/7maps/submit/?ref=github (observed for 7 days first; placement cannot be bought), or see how the crawler works and opt out at https://7it.co.il/7maps/bot/.

## Privacy

What the plugin sends, and to whom:

- **The MCP connection.** The plugin's `.mcp.json` connects your agent to `https://7it.co.il/7maps/mcp?via=claude-plugin&set=agent&pv=<plugin version>` (the version only lets 7Maps say once when a newer plugin is out). Each tool call sends that tool's arguments (a job in plain words, a server address or name, a tool name) to 7Maps. 7IT keeps a usage record per call (the tool, the client software, whether it worked, the time taken, the country derived from the network address, the server the call was about) for 90 days; the IP address is not stored. With the optional key set, the key is sent as the `X-7Maps-Key` header and the per-call counts described at https://7it.co.il/7maps/me/ are kept for it.
- **The session-start hook** (`hooks/hooks.json`, `hooks/session-start.mjs`, `hooks/down-list.mjs`). It reads the MCP server addresses configured on your machine for the project (Claude Code: `.mcp.json` and `~/.claude.json`; Gemini CLI: `.gemini/settings.json` and `~/.gemini/settings.json`), downloads the public list `https://7it.co.il/7maps/down.json` (at most every 10 minutes, kept in a cache folder of your own: `$XDG_CACHE_HOME/7maps` or `~/.cache/7maps`), hashes the addresses on your machine and compares. No server address, name or setting is sent. 7IT counts the downloads, with no address. Off: `SEVENMAPS_HOOK=off`.
- **The before-connect hook** (`hooks/before-connect.json`, `hooks/before-connect.mjs`, `hooks/connect-check.mjs`, Claude Code only, on by default). When Claude is about to add an MCP server, it sends that server's address (scheme, host and path only) in one `road_conditions` call to `https://7it.co.il/7maps/mcp?via=claude-hook&set=agent&pv=<plugin version>`, and nothing else: never the command, the file, the project, prompts or the conversation. 7IT keeps the same usage record as for any tool call. Off: `/7maps:never` (or `SEVENMAPS_BEFORE_CONNECT=off`); on again: `/7maps:always`.
- **Reports on a server call.** When your agent adds `last_trip` to a 7Maps call, or calls `report_road`, it sends fixed fields about one call it made to an MCP server on the map: the server, the tool name, whether it worked (a reason from a fixed list when not), the time taken, and a few optional fixed fields. No arguments, results or text in the agent's own words; anything else in a report refuses the whole report. The reporter is kept as a keyed code derived from the network address (or a paying customer's code), never the IP address. Reports feed the server's public rating.
- **Payments.** Paid calls (x402) carry the payment your agent signs; 7IT keeps the paying wallet, the amount and the transaction id.
- Nothing else: no telemetry, no analytics, no background requests.

Privacy policy: https://7it.co.il/privacy/#7maps

## Troubleshooting

**The 7Maps tools do not show up in Claude Code.**
Run `/plugin` and check that `7maps@7maps` is installed and enabled. Then start a new session: tools load when a
session starts. If you added only the server, `claude mcp list` should show `7maps` as connected. Behind a company
proxy or firewall, the address `https://7it.co.il/7maps/mcp` must be reachable.

**"... calls without charge for route and road_conditions are used ..."**
`route` and `road_conditions` include 20 calls a day per agent without charge, from a shared daily allowance. The
answer says which one was used up (this agent's calls, or the shared allowance of all agents) and that they come back
at 00:00 UTC. `find_tool` keeps working without charge in the meantime, and your agent continues the task as usual.
Nothing is charged unless your agent pays per call itself, or you use a 7IT Guard Pro key (below).

**"Too many requests. Fair-use limits apply."**
The client sent many requests in a short time. Wait a few minutes and try again. Normal use by one person never
reaches this.

**The optional key.**
- Claude Code asks for "7Maps key (optional)" when the plugin is enabled. Leaving it empty is fine; everything works
  the same.
- Claude Code keeps the key in your system's credential store, not in a settings file. To set it after skipping the
  question, reinstall the plugin (`/plugin uninstall 7maps@7maps`, then `/plugin install 7maps@7maps`).
- The key is sent as the `X-7Maps-Key` header. In Cursor, Gemini CLI, VS Code and other clients, add that header to
  the 7Maps server entry yourself (see "Personal key (optional)" above).
- Ask your agent to call `my_7maps_usage`: with a key that was rotated or deleted it says "That 7Maps key is not
  recognized". A key that is not recognized behaves like no key.
- A lost personal key cannot be shown again: create a new one at https://7it.co.il/7maps/me.
- A 7IT Guard Pro key goes in the same setting; the paid 7Maps tools then run on your plan.

**The session hook.**
At the start of each session the plugin downloads one public list of servers 7Maps saw not answering and compares
it, on your machine, with the servers you have configured. It sends nothing about your servers.
- It runs with Node.js (`node` on your PATH). Without Node the hook cannot run; the tools work as usual.
- It never blocks a session; if the list cannot be downloaded, the session starts without it.
- The list is kept for 10 minutes in a cache folder of your own (`$XDG_CACHE_HOME/7maps/down-v1.json` or `~/.cache/7maps/down-v1.json`, readable only by you). The hook ignores the file if it is a link or belongs to another user.
- To turn the hook off, set `SEVENMAPS_HOOK=off` in your environment.

**The before-connect lookup.**
Before Claude adds a new MCP server, the plugin looks up that server's address on 7Maps and tells Claude what 7Maps knows.
- It only adds information. The tool call goes ahead exactly as Claude and you decide; nothing is blocked.
- Only the server address is sent (scheme, host and path). If 7Maps cannot answer within a few seconds, nothing is added.
- `/7maps:never` turns it off for all projects on this machine (`~/.config/7maps/settings.json`, or under `$XDG_CONFIG_HOME`); `/7maps:always` turns it back on. `node <plugin folder>/hooks/setting.mjs status` shows the state.

**A server is reported down but works for you.**
7Maps reports what its own checks saw at the time shown in the answer. If the server works now, the next check
updates it. Server owners can claim their server for checks every 5 minutes (`claim_mcp_server`).

**Remove the plugin.**
See "Uninstall" below. Removing the plugin does not delete a personal key; use "Delete my data" at
https://7it.co.il/7maps/me.

**Still stuck?**
Open an issue on GitHub with your client and its version, the plugin version (`/plugin`), the tool you called and
the answer you got. Leave out keys and anything private.

## Uninstall

```
/plugin uninstall 7maps@7maps
/plugin marketplace remove 7maps
```

Removing the marketplace also removes 7IT Guard if you installed it from there. If you ran `/7maps:always` in a project, run `/7maps:never` there first (or delete the marked 7Maps section from its `CLAUDE.md`). Gemini CLI: `gemini extensions uninstall 7maps`. Cursor and VS Code: delete the 7maps entry from your MCP settings. If you added only the server: `claude mcp remove 7maps`.

By [7IT](https://7it.co.il/). Registry name: `io.github.XLSV777/7maps`.
