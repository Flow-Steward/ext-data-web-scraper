# Changelog

## Unreleased

- Add a Web Scraper Agent Plugin link to **Support**. Releases now include
  separate ChatGPT and Claude packages for setup, bounded runs and diagnostics.
  Claude Code installs the plugin from this repository's marketplace.

- Synchronize the vendored service contract with web-scraper-service
  `v0.2.2` (`255c56f`). CI compares the schemas, OpenAPI definition and example
  fixtures with that release commit.
- Document the robots.txt operator setting. An unchecked **Ignore robots.txt**
  respects robots.txt. Service 0.2.2 allows explicit overrides unless the operator
  sets `WSS_ALLOW_ROBOTS_OVERRIDE=0`.
