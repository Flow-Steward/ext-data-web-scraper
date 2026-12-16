---
name: web-scraper-troubleshoot
description: Diagnose a Flow Steward Web Scraper job with zero samples, missing fields, duplicates, partial results or a busy site. Compare exports and trace the job through the scraper run and completion webhook.
---

# Diagnose a scrape

Start from the exact Flow Steward job, project and profile. Use `job_status`, `job_errors`, `job_trace` and `job_result` when available. Locate the first failing step and preserve both the Flow Steward job ID and the scraper run ID when one exists. If no job is known, use the project's `job_list` to locate it.

- **Fetch samples returned zero.** Read what it tried, including the discovery source, URL shapes and page statuses. A successful response for the landing page alone says little about product samples. Check **Analyze site** for the sitemap and discovery recommendation. Compare a confirmed product page with a navigation page. Use a selector that identifies the product or narrow the extract-only URL filter with evidence. A category start and traversal scope are useful when the sitemap is unsuitable. Report access denials as such.
- **Fields are empty or variants are missing.** Inspect the matched samples, per-field mapping fill and any `variant_summary`. Confirm that the fields appear on the sampled variant pages and keep fields optional when the site only shows them on some products. Use **Build a new mapping** after changing the mapping assumptions, then validate on a fresh bounded run.
- **Site busy or waiting for the result.** A skipped start can finish successfully without starting a crawl. Check the existing run ID on **Runs** for the same profile. Cancelling a Flow Steward job does not stop the crawl in the service. When the scraper run is terminal but the Flow Steward job is still waiting, check delivery and handling of the matching event in **Scraper events**. Stop, resume or resend only for the specific authorized run.
- **Partial or duplicate results.** Read the stop reason and missed-page summary as well as export counts. Compare both exports at the same scope using source URL and variant identity where available. Preserve distinct variants and report rows added or lost, plus blank fields within shared records. If only a preview is accessible, report it as a preview and point to the result artifact.

Report the evidence, what it establishes and the smallest allowed next check. Avoid using a broader crawl as the first diagnostic.
