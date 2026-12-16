# Web Scraper Agent Plugin

Use ChatGPT or Claude to configure the Web Scraper extension, run a small
catalogue trial and diagnose its result. The plugin works with the Web Scraper
extension and its self-hosted service. It connects through the authenticated
MCP connection provided by your Flow Steward installation.

## Download the package

Claude Code installs the plugin from this repository and needs no download; see
[Claude Code](#claude-code). For ChatGPT, Claude chat and Cowork, open
[Web Scraper releases](https://github.com/Flow-Steward/ext-data-web-scraper/releases)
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

## Claude Code

1. Connect Claude Code to Flow Steward. In Flow Steward, open **AI agents**,
   choose **Claude Code** and follow the steps for the **Flow Steward Operator**
   plugin: download it, install it and paste your personal token when asked.
   Operator provides the MCP connection; Web Scraper Agent adds the scraper
   skills and uses that connection. The token must allow running workflows. If
   Claude Code is already connected to this installation, skip this step.
2. In a terminal, install Web Scraper Agent:

   ```bash
   claude plugin marketplace add Flow-Steward/ext-data-web-scraper
   claude plugin install web-scraper-agent@flow-steward-web-scraper
   ```

3. Start a new session. `/plugin` lists **Web Scraper Agent** as installed, and
   its skills appear as `/web-scraper-agent:web-scraper-setup`,
   `/web-scraper-agent:web-scraper-test-run` and
   `/web-scraper-agent:web-scraper-troubleshoot`. Claude also picks them up from
   an ordinary request.

This installs the current plugin from the `main` branch. To update it later,
run these commands and start a new session:

```bash
claude plugin marketplace update flow-steward-web-scraper
claude plugin update web-scraper-agent@flow-steward-web-scraper
```

To use the plugin of an older extension version, or to try it without installing,
download `web-scraper-agent-claude.zip` from that release and start Claude Code
with `claude --plugin-dir "/path/to/web-scraper-agent-claude.zip"`. This loads the
plugin for that session only.

## Claude chat and Cowork

1. Open **Customize → Plugins** and upload `web-scraper-agent-claude.zip`.
2. In Flow Steward, open **AI agents** and follow the Claude connection
   instructions for your installation. Add and enable the remote connector under
   **Customize → Connectors**, sign in and grant access to the project.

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
