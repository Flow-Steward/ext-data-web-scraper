#!/usr/bin/env python3
"""Build the two Web Scraper Agent Plugin assets for the extension release."""

from __future__ import annotations

import json
import zipfile

from package_extension import ROOT, manifest_field

PLUGIN_NAME = "web-scraper-agent"
SOURCE = ROOT / "agent-plugin"


def main() -> None:
    version = manifest_field("version")
    output = ROOT / "dist" / "agent-plugins"
    output.mkdir(parents=True, exist_ok=True)
    skill_files = sorted((SOURCE / "skills").rglob("*.md"))
    if not skill_files:
        raise SystemExit("No Web Scraper Agent Plugin skills found")

    # The Claude manifest stays where Claude Code reads it: agent-plugin/ is also the
    # plugin root that .claude-plugin/marketplace.json installs from this repository.
    for client, source_path, manifest_path, prefix in (
        ("chatgpt", "chatgpt/plugin.json", "plugin.json", f"plugins/{PLUGIN_NAME}/"),
        ("claude", ".claude-plugin/plugin.json", ".claude-plugin/plugin.json", ""),
    ):
        source_manifest = SOURCE / source_path
        manifest = json.loads(source_manifest.read_text(encoding="utf-8"))
        manifest["version"] = version
        filename = output / f"{PLUGIN_NAME}-{client}.zip"

        with zipfile.ZipFile(filename, "w", compression=zipfile.ZIP_DEFLATED) as archive:
            archive.writestr(f"{prefix}{manifest_path}", json.dumps(manifest, indent=2) + "\n")
            for path in skill_files:
                archive.write(path, f"{prefix}{path.relative_to(SOURCE).as_posix()}")
            archive.write(ROOT / "LICENSE", f"{prefix}LICENSE")
            archive.write(ROOT / "NOTICE", f"{prefix}NOTICE")
            archive.write(ROOT / "docs" / "agent-plugin.md", f"{prefix}README.md")
            if client == "chatgpt":
                archive.write(
                    SOURCE / client / "marketplace.json", ".agents/plugins/marketplace.json"
                )
        print(filename.relative_to(ROOT))


if __name__ == "__main__":
    main()
