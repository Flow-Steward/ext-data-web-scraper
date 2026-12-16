---
name: web-scraper-setup
description: Help install or reconnect the Flow Steward Web Scraper service, profile or workflow. Use for Docker Compose setup, missing projects or connections, service tests and secret approval.
---

# Set up Web Scraper

1. Ask for the Flow Steward project if it is ambiguous. For live checks, connect to the user's installation via **AI agents** and use its authenticated MCP tools. List the project's workflows with `workflow_list`. Read `workflow_contract` for the linked **Scrape a site** workflow and check its readiness. If MCP is unavailable, guide the user through the corresponding screens and label checks they need to perform.
2. On a new installation, use the [service's Docker Compose instructions](https://github.com/Flow-Steward/web-scraper-service#run-with-docker-compose-recommended). The service must be reachable from the Flow Steward runtime. Use the image and configuration supported by the installed extension version. For existing deployments, inspect the connection before proposing a redeploy.
3. In the extension's **Profiles** page, save the service URL and API token, have the user choose **Approve use of secrets**, then use **Test service**. Enter credentials only in the profile or server configuration. Ask for the test outcome, never the secret value.
4. Link **Scrape a site** and **Scraper events** to the project. Bind the scraper profile and follow the extension's **Guide** for the signed completion webhook and the project model route. Reapprove secrets after saving changed credentials if Flow Steward requests it.
5. Check workflow readiness again. Report the project, profile, service test outcome and remaining setup steps. Use the installed extension's **Guide** or the matching release of the [setup guide](https://github.com/Flow-Steward/ext-data-web-scraper/blob/main/docs/setup-guide.md) for version-specific screens.

For an authorized bounded collection, use the Web Scraper test-run skill.
