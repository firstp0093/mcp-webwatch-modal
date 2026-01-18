# mcp-webwatch-modal

An MCP server (SSE transport) that lets MCP clients manage website-change monitors via a ChangeDetection.io instance.

This runs on Modal as a web endpoint and proxies tool calls to ChangeDetection.io's API.

## What you need

- A ChangeDetection.io instance (self-hosted or otherwise) with API enabled.
- An API key from ChangeDetection.io (Settings -> API). The API uses the `x-api-key` header.
- A Modal account/workspace.

## Configuration

Set these environment variables for the Modal deployment:

- `CHANGEDETECTION_URL` = base URL of your ChangeDetection.io, e.g. `https://changedetection.example.com`
- `CHANGEDETECTION_API_KEY` = your API key

## Deploy to Modal

From this repo, deploy the Modal app:

- `modal deploy modal_app.py`

Modal web endpoints run on-demand and will cold-start on the first request.

After deploy, Modal will give you a public URL for the web endpoint (based on the `label`).

## Connecting an MCP client

This server is started in SSE transport mode.

Use the Modal endpoint URL as your MCP server URL in your client (SSE).

Modal + MCP notes
Modal’s @modal.web_server(port) pattern exposes a container port as a web endpoint (serverless/autoscaling), which matches the “run a server process on port 8000” approach used above.[[modal](https://modal.com/docs/guide/webhooks)]
MCP’s standard HTTP transport includes “HTTP with Server-Sent Events (SSE)”, which is why the FastMCP server is run in SSE mode.[[modelcontextprotocol](https://modelcontextprotocol.info/specification/draft/basic/transports/)]
ChangeDetection.io’s API docs show watch-management endpoints under /api/v1/watch and require the x-api-key header, which the MCP tools above send on every request.[[changedetection](https://changedetection.io/docs/api_v1/index.html)]
