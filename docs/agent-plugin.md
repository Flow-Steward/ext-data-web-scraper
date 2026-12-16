# Web Scraper Agent Plugin

Use ChatGPT or Claude to configure the Web Scraper extension, run a small
catalogue trial and diagnose its result. The plugin works with the Web Scraper
extension and its self-hosted service. It connects through the authenticated
MCP connection provided by your Flow Steward installation.

## Download the package

Open [Web Scraper releases](https://github.com/Flow-Steward/ext-data-web-scraper/releases)
and select your installed extension version. Its release assets include
`web-scraper-agent-chatgpt.zip` and `web-scraper-agent-claude.zip` when the
plugin is available. The plugin manifest is stamped with that extension
version. To check your installed version, open the Web Scraper extension card.
The [manual setup guide](https://github.com/Flow-Steward/ext-data-web-scraper/blob/main/docs/setup-guide.md)
is also available under **Guide**.

## ChatGPT

1. Extract `web-scraper-agent-chatgpt.zip` into a folder you can keep. The
   folder contains a local marketplace and the Web Scraper Agent plugin.
2. In a terminal, run `codex plugin marketplace add "/path/to/extracted-folder"`
   with the [Codex CLI](https://developers.openai.com/codex/cli). Point it to the
   folder containing `.agents/plugins/marketplace.json`.
3. Restart the ChatGPT desktop app. In **Plugins**, choose the **Flow Steward
   Web Scraper** marketplace and install the plugin. This package uses the
   desktop app's local marketplace.
4. In Flow Steward, open **AI agents** and follow the ChatGPT connection
   instructions. Add the custom MCP server using your installation's URL,
   sign in and grant access to the project. In a new conversation, enable both
   Web Scraper Agent and the Flow Steward connection. Workspace policies may
   restrict custom MCP connections or local plugins.

See [OpenAI's local plugin installation guide](https://developers.openai.com/plugins/build/plugins#install-a-local-plugin-manually)
and [custom MCP connection instructions](https://developers.openai.com/plugins/deploy/connect-chatgpt).

## Claude

1. In Claude or Cowork, open **Customize → Plugins** and upload
   `web-scraper-agent-claude.zip`. For a local Claude Code session, extract
   the ZIP to a directory and use `claude --plugin-dir "/path/to/extracted-folder"`.
2. From **AI agents** in Flow Steward, follow the Claude connection instructions
   for your installation. In Claude chat or Cowork, add and enable the remote
   connector under **Customize → Connectors**. In Claude Code, use the
   connection command shown for Claude Code. Sign in and grant access to the
   project.

See [plugins in Claude](https://support.claude.com/en/articles/13837440-use-plugins-in-claude)
and [Claude's remote connector requirements](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp).

## Try a small run

In a fresh conversation, provide the project, a catalogue you are authorized to
collect, and the fields you need. For example:

> In the Demo project, run a trial for this catalogue: [your URL]. Collect title,
> SKU, price and variant size when available. Find the sitemap automatically.
> Limit the trial to 10 records and 30 pages. Show the run and result links,
> the stop reason and which fields are missing.

Check that the agent finds the project workflow, starts one bounded job and
reports the actual result. For a setup check, ask it to verify whether the
project workflow is ready without starting a crawl. For a troubleshooting check,
give it an existing skipped or partial job and ask what the recorded evidence
shows. The same three skills are distributed to both clients.
