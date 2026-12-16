"""The release produces two installable agent packages from one skill source."""

from __future__ import annotations

import json
import subprocess
import sys
import zipfile
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
SKILLS = ("web-scraper-setup", "web-scraper-test-run", "web-scraper-troubleshoot")


def test_agent_plugin_assets_match_the_extension_version_and_share_skills():
    subprocess.run(
        [sys.executable, ".github/scripts/package_agent_plugin.py"], cwd=ROOT, check=True
    )
    extension = yaml.safe_load((ROOT / "extension.yaml").read_text(encoding="utf-8"))
    output = ROOT / "dist" / "agent-plugins"
    with (
        zipfile.ZipFile(output / "web-scraper-agent-chatgpt.zip") as chatgpt,
        zipfile.ZipFile(output / "web-scraper-agent-claude.zip") as claude,
    ):
        marketplace = json.loads(chatgpt.read(".agents/plugins/marketplace.json"))
        [entry] = marketplace["plugins"]
        prefix = entry["source"]["path"].removeprefix("./") + "/"
        manifests = [
            json.loads(chatgpt.read(prefix + "plugin.json")),
            json.loads(claude.read(".claude-plugin/plugin.json")),
        ]
        for manifest in manifests:
            assert manifest["name"] == entry["name"] == "web-scraper-agent"
            assert manifest["version"] == extension["version"]
        for name in SKILLS:
            skill_path = f"skills/{name}/SKILL.md"
            source = (ROOT / "agent-plugin" / skill_path).read_bytes()
            assert chatgpt.read(prefix + skill_path) == claude.read(skill_path) == source
            frontmatter = yaml.safe_load(source.decode("utf-8").split("---", 2)[1])
            assert frontmatter["name"] == name and frontmatter["description"]
        assert set(chatgpt.namelist()) == {
            ".agents/plugins/marketplace.json",
            *(prefix + path for path in ["plugin.json", "LICENSE", "NOTICE", "README.md"]),
            *(prefix + f"skills/{name}/SKILL.md" for name in SKILLS),
        }
        assert set(claude.namelist()) == {
            ".claude-plugin/plugin.json",
            "LICENSE",
            "NOTICE",
            "README.md",
            *(f"skills/{name}/SKILL.md" for name in SKILLS),
        }
