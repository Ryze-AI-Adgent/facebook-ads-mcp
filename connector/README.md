# Ryze AI connector

This plugin adds Ryze AI's remote MCP server to Claude Code as `ryze`. It gives Claude access to the platforms connected in your Ryze workspace, including Meta Ads and Shopify.

Add this repository's marketplace, then enter this command at the Claude Code prompt:

```text
/plugin install ryze-connector@facebook-ads-mcp
```

In Claude.ai or Claude Desktop, add `https://connector.get-ryze.ai/mcp` under **Settings > Connectors > Add custom connector**. Connect Meta Ads inside Ryze and start a new Claude chat. For the pixel check, connect Shopify to pull orders. [Ryze setup guide](https://help.get-ryze.ai/claude/connect?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-facebook-ads-mcp&utm_content=connector_readme_claude)

Keep tool approval on. The pacing skill can apply a budget change and the launch brief can pause a qualifying ad after launch. Both need your confirmation for each change. The placement and pixel skills read data only. [Ryze permissions guide](https://help.get-ryze.ai/claude/permissions?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-facebook-ads-mcp&utm_content=connector_readme_permissions)

To remove the plugin, run `/plugin uninstall ryze-connector@facebook-ads-mcp`.
