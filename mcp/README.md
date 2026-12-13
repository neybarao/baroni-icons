# Baroni Icons MCP

Node.js 20+. Clone the repository, enter mcp, run npm install and npm test.
Configure a stdio MCP client with:

```json
{"mcpServers":{"baroni-icons":{"command":"node","args":["/absolute/path/baroni-icons/mcp/server.mjs"]}}}
```

Tools: search_icons, get_icon, list_categories. Search supports English and selected Portuguese synonyms; it is lexical, not embedding-based. No API key required. The default source is the public Baroni catalog. npm pack creates an installable package; registry publication is not yet confirmed.
