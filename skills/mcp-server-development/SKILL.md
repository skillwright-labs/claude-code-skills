---
name: mcp-server-development
description: Build, test and ship Model Context Protocol (MCP) servers that give AI assistants like Claude tools, resources and prompts, covering when MCP fits vs. a plain API or CLI, the official Python SDK (FastMCP) and TypeScript SDK, designing tools (names, descriptions, input schemas, structured output, errors), resources and prompts, transports (stdio for local, Streamable HTTP for remote), authentication for remote servers (OAuth), connecting to Claude Code (claude mcp add, .mcp.json scopes) and Claude Desktop, testing with MCP Inspector, security (least privilege, input validation, prompt injection via tool results, secrets handling), keeping tool output small, logging without corrupting stdio, packaging and versioning. Use when someone wants to build an MCP server, expose an internal API or database to Claude, debug a server that won't connect, or design better tools for an AI agent.
---

# MCP Server Development

## 1. Context

What the server should let the AI do (read-only lookups vs. actions with side effects), the system behind it (REST API, database, files, CLI), language preference (Python or TypeScript are best supported), local (one user's machine) vs. remote (shared, hosted), auth needs, which client (Claude Code, Claude Desktop, other MCP clients), and the exact error or log output for connection problems.

## 2. When MCP fits

MCP is a standard way to give AI clients **tools** (functions the model can call), **resources** (data the client can read and attach) and **prompts** (reusable templates). It fits when several clients should share the same integration, or when you want the AI to call your system safely through a narrow, documented interface. For a one-off script, a CLI the agent can run may be simpler.

## 3. Python (official SDK)

The examples below use the v1 SDK APIs (pin `"mcp[cli]<2"` and `@modelcontextprotocol/sdk@1`). The v2 SDKs rename and split things (Python: `from mcp.server import MCPServer` instead of `FastMCP`; TypeScript: separate `@modelcontextprotocol/server` and `/client` packages with zod v4 `z.object(...)` schemas): check the current README and migration guide before mixing versions.


```python
# server.py   (pip install "mcp[cli]<2"  or  uv add "mcp[cli]<2")
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("orders")

@mcp.tool()
def get_order(order_id: str) -> dict:
    """Look up one order by its ID (e.g. "A-1042"). Returns status, items and total."""
    order = db_lookup(order_id)            # your code
    if order is None:
        raise ValueError(f"No order {order_id}. Check the ID format, e.g. A-1042.")
    return {"id": order.id, "status": order.status, "total": str(order.total)}

@mcp.resource("orders://recent")
def recent_orders() -> str:
    """The 20 most recent orders as CSV."""
    return to_csv(db_recent(20))

if __name__ == "__main__":
    mcp.run()          # stdio transport by default
```
Type hints and docstrings become the tool's input schema and description.

## 4. TypeScript (official SDK)

```ts
import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import { z } from "zod";

const server = new McpServer({ name: "orders", version: "1.0.0" });

server.registerTool(
  "get_order",
  {
    description: "Look up one order by its ID (e.g. \"A-1042\"). Returns status, items and total.",
    inputSchema: { orderId: z.string().describe("Order ID like A-1042") },
  },
  async ({ orderId }) => {
    const order = await lookup(orderId);
    if (!order) {
      return { isError: true, content: [{ type: "text", text: `No order ${orderId}.` }] };
    }
    return { content: [{ type: "text", text: JSON.stringify(order) }] };
  }
);

await server.connect(new StdioServerTransport());
```
SDK APIs evolve: check the current README for method names (older examples use `server.tool(...)`).

## 5. Designing good tools

- **Few, task-shaped tools** beat a 1:1 mirror of every API endpoint ("find_customer_orders" rather than five low-level calls).
- **Descriptions are prompts**: say what it does, when to use it, input formats with examples, and what it returns. Name parameters clearly.
- **Constrain inputs**: enums, formats, max lengths; validate on the server anyway.
- **Small, relevant output**: paginate, filter, truncate long text, return IDs and summaries, and offer a detail tool; huge outputs waste the model's context.
- **Helpful errors**: say what went wrong and how to fix it, so the model can retry correctly.
- **Separate read and write tools**; make destructive actions explicit, and consider requiring a confirmation parameter or a dry-run mode. Clients can show tool annotations (read-only, destructive hints), but don't rely on them for security.

## 6. Transports

- **stdio**: the client launches the server as a subprocess; for local tools. **Never print to stdout** except protocol messages: log to stderr or a file (protocol-level logging is deprecated in the latest spec), or stdout corruption breaks the connection.
- **Streamable HTTP**: for remote/shared servers (replaced the older HTTP+SSE transport in the 2025 spec revisions, and the 2026-07-28 spec revision made it stateless, with no session ID or initialize handshake); put it behind HTTPS, add authentication (the spec defines OAuth-based authorization for remote servers; Client ID Metadata Documents are now preferred over dynamic client registration), and validate the Origin header for local HTTP servers to prevent DNS rebinding.

## 7. Connecting to clients

Claude Code:
```bash
claude mcp add orders -- python /path/to/server.py            # local stdio server
claude mcp add --transport http docs https://example.com/mcp  # remote server
claude mcp list
```
Scopes: local (default, just you in this project), project (checked-in `.mcp.json` shared with the team), user (all your projects). Use `/mcp` inside Claude Code to see status and authenticate. Options go before the server name: `claude mcp add --env API_KEY=$API_KEY --scope project orders -- python /path/to/server.py`. Don't commit secrets in `.mcp.json`; it expands `${VAR}` and `${VAR:-default}` from the environment.

Claude Desktop: add the server to its config file (`claude_desktop_config.json`) under `mcpServers` with `command`, `args` and `env`, then restart the app; or install a packaged desktop extension.

## 8. Testing and debugging

- **MCP Inspector**: `npx @modelcontextprotocol/inspector python server.py` (or `uv run mcp dev server.py` with the Python SDK's `cli` extra) to list tools, call them with test inputs, and see raw messages.
- Unit-test tool functions directly, without the protocol.
- Connection failures: wrong absolute path or interpreter (use the full path to the venv's Python or `uv run`), missing dependencies in that environment, stdout logging, server crashing on startup (run the command manually), missing env vars.

## 9. Security

- Least privilege: read-only DB users or scoped API tokens; only expose what's needed.
- Validate and sanitize inputs (no SQL string building, path traversal checks for file tools: resolve paths and confirm they stay within an allowed root).
- **Tool results can contain prompt injection** (e.g. text from web pages, emails, tickets): return data as data, and keep risky actions behind confirmations.
- Secrets in environment variables or a secret manager, never in tool output or logs.
- Rate-limit expensive calls; audit-log write actions.
- Remote servers: authenticate every request, scope tokens per user, don't pass tokens through to upstream APIs unless designed for it.

## 10. Shipping

Version the server, document tools and required env vars in the README, pin dependencies, publish as a package (PyPI/npm, runnable via `uvx`/`npx`) or container, and consider listing in the MCP registry. Keep backward compatibility in tool names and parameters, since clients' prompts and habits depend on them.

## Output

A tool design (names, descriptions, schemas, outputs), working server code in Python or TypeScript, client configuration commands, an Inspector test plan, a security checklist, and fixes for connection or runtime errors.
