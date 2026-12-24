"""Builds the upload files in dist/.

Usage: python scripts/build.py

- dist/muralink-plugin.zip: the whole plugin (connector + skills) for
  Claude's Customize > Plugins > Add > Upload plugin, or an organization upload.
- dist/skills/<name>.zip: one skill each, for Customize > Skills > Upload skill.
"""
import json
import pathlib
import shutil
import sys
import zipfile

import validate

ROOT = pathlib.Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"


def main() -> int:
    if validate.main():
        return 1
    shutil.rmtree(DIST, ignore_errors=True)
    (DIST / "skills").mkdir(parents=True)
    marketplace = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text(encoding="utf-8"))
    for entry in marketplace["plugins"]:
        plugin = (ROOT / entry["source"]).resolve()
        guides = sorted((plugin / "skills").glob("*/SKILL.md"))
        # Package the public files explicitly. A local file can be ignored by Git and still exist on disk.
        with zipfile.ZipFile(DIST / f"{entry['name']}-plugin.zip", "w", zipfile.ZIP_DEFLATED) as archive:
            for path in [plugin / ".claude-plugin/plugin.json", plugin / ".mcp.json", *guides]:
                archive.write(path, path.relative_to(plugin).as_posix())
        for guide in guides:
            name = guide.parent.name
            with zipfile.ZipFile(DIST / "skills" / f"{name}.zip", "w", zipfile.ZIP_DEFLATED) as archive:
                archive.write(guide, f"{name}/SKILL.md")
    for path in sorted(DIST.rglob("*.zip")):
        print(path.relative_to(ROOT).as_posix())
    return 0


if __name__ == "__main__":
    sys.exit(main())
