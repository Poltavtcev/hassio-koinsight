# Home Assistant Add-on: Gramps Web MCP

MCP server for [Gramps Web](https://github.com/Scormave/gramps-web-mcp). Gives AI agents structured, tool-based access to family trees through the Model Context Protocol.

## Configuration

1. Set **`gramps_api_url`** (e.g. `https://gramps.example.com` or local URL) and **`gramps_tree_id`**.
2. Provide **`gramps_username`** + **`gramps_password`** (or **`gramps_refresh_token`**).
3. Start the add-on.
4. Connect your MCP client to `http://<your-ha-ip>:8084/mcp`.
