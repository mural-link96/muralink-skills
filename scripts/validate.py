"""Checks the plugin manifests and every skill before a release.

Usage: python scripts/validate.py [--mcp-repo PATH]

With --mcp-repo, every backticked snake_case name in a skill (tool names and
their inputs) must appear in that repository's server source, so a renamed or
removed tool is caught here instead of by a confused user.
"""
import argparse
import json
import pathlib
import re
import sys
from urllib.parse import urlsplit

ROOT = pathlib.Path(__file__).resolve().parent.parent
# Claude apps reject frontmatter keys outside the Agent Skills specification.
ALLOWED_KEYS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
NAME = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
IDENTIFIER = re.compile(r"`([a-z][a-z0-9]*(?:_[a-z0-9]+)+)")

errors: list[str] = []


def fail(message: str) -> None:
    errors.append(message)


def load_json(path: pathlib.Path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        fail(f"{path.relative_to(ROOT)}: {error}")


def frontmatter(path: pathlib.Path) -> tuple[dict[str, str], str]:
    text = path.read_text(encoding="utf-8")
    match = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not match:
        fail(f"{path.relative_to(ROOT)}: missing --- frontmatter")
        return {}, text
    fields = {}
    for line in match.group(1).splitlines():
        key, _, value = line.partition(":")
        fields[key.strip()] = value.strip()
    return fields, text[match.end():]


def check_plugins() -> list[pathlib.Path]:
    marketplace = load_json(ROOT / ".claude-plugin/marketplace.json") or {}
    plugin_dirs = []
    for entry in marketplace.get("plugins", []):
        directory = (ROOT / entry["source"]).resolve()
        manifest = load_json(directory / ".claude-plugin/plugin.json")
        if not manifest:
            continue
        if manifest.get("name") != entry.get("name"):
            fail(f"marketplace name {entry.get('name')!r} differs from plugin.json {manifest.get('name')!r}")
        if manifest.get("mcpServers") != "./.mcp.json":
            fail("plugin.json must reference ./.mcp.json")
        config = load_json(directory / ".mcp.json") or {}
        servers = config.get("mcpServers")
        server = servers.get("muralink") if isinstance(servers, dict) else None
        url = server.get("url") if isinstance(server, dict) else None
        if not isinstance(url, str) or config != {"mcpServers": {"muralink": {"type": "http", "url": url}}}:
            fail(".mcp.json must contain only the public Muralink HTTP server type and URL")
        else:
            endpoint = urlsplit(url)
            if (endpoint.scheme != "https" or not endpoint.hostname or endpoint.username is not None
                    or endpoint.query or endpoint.fragment):
                fail(".mcp.json requires an HTTPS endpoint without credentials, query or fragment")
        plugin_dirs.append(directory)
    if not plugin_dirs:
        fail("marketplace.json lists no plugins")
    return plugin_dirs


def check_skills(plugin_dir: pathlib.Path, source: str | None) -> int:
    skills = sorted((plugin_dir / "skills").glob("*/SKILL.md"))
    for path in skills:
        where = path.relative_to(ROOT)
        fields, body = frontmatter(path)
        extra = set(fields) - ALLOWED_KEYS
        if extra:
            fail(f"{where}: frontmatter keys not allowed in Claude apps: {sorted(extra)}")
        name, description = fields.get("name", ""), fields.get("description", "")
        if name != path.parent.name or not NAME.match(name) or len(name) > 64:
            fail(f"{where}: name must match the folder and use lowercase words with hyphens")
        if not description or len(description) > 1024:
            fail(f"{where}: description must be 1-1024 characters (has {len(description)})")
        if len(body.splitlines()) > 500:
            fail(f"{where}: keep SKILL.md under 500 lines; move detail into references/")
        if source is not None:
            for identifier in sorted(set(IDENTIFIER.findall(body))):
                if not re.search(rf"\b{re.escape(identifier)}\b", source):
                    fail(f"{where}: `{identifier}` is not in the MCP server source")
    return len(skills)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--mcp-repo", type=pathlib.Path, help="muralink-mcp checkout to check tool names against")
    args = parser.parse_args()
    source = None
    if args.mcp_repo:
        files = [*args.mcp_repo.glob("server/src/**/*.ts"), *args.mcp_repo.glob("contracts/**/*.ts")]
        source = "\n".join(path.read_text(encoding="utf-8") for path in files)
        if not source:
            fail(f"no TypeScript found under {args.mcp_repo}")
    count = sum(check_skills(directory, source) for directory in check_plugins())
    for message in errors:
        print(f"error: {message}")
    print(f"{count} skills checked, {len(errors)} problems")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
