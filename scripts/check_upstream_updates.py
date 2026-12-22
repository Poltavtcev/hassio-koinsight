#!/usr/bin/env python3
"""
check_upstream_updates.py

Checks GitHub API for upstream releases of Home Assistant add-ons in this repository.
When a new upstream release is found:
1. Bumps `version` in the add-on's `config.yaml`.
2. Updates version in `Dockerfile` (if pinned via ARG).
3. Adds an entry to `CHANGELOG.md`.

Can be run locally or in GitHub Actions.
"""

import os
import sys
import json
import re
import urllib.request
from datetime import datetime

GITHUB_TOKEN = os.environ.get("GITHUB_TOKEN", "")

HEADERS = {
    "User-Agent": "hassio-addon-updater/1.0",
    "Accept": "application/vnd.github.v3+json"
}
if GITHUB_TOKEN:
    HEADERS["Authorization"] = f"Bearer {GITHUB_TOKEN}"

# Map add-on folder -> upstream GitHub repo and version parsing config
ADDONS = {
    "gramps-web-mcp": {
        "repo": "Scormave/gramps-web-mcp",
        "tag_prefix": "v",
        "dockerfile_arg": "GRAMPS_MCP_VERSION",
        "name": "Gramps Web MCP"
    },
    "sleep-dashboard": {
        "repo": "Okalash/sleep-dashboard",
        "tag_prefix": "v",
        "dockerfile_arg": "SLEEP_DASHBOARD_VERSION",
        "name": "Sleep Dashboard"
    },
    "crosspoint-sync": {
        "repo": "crosspoint-reader/crosspoint-sync",
        "tag_prefix": "v",
        "dockerfile_arg": "CROSSPOINT_SYNC_VERSION",
        "name": "CrossPoint Sync"
    },
    "bambuddy": {
        "repo": "maziggy/bambuddy",
        "tag_prefix": "v",
        "name": "BamBuddy"
    },
    "calibre-web-automated": {
        "repo": "crocodilestick/Calibre-Web-Automated",
        "tag_prefix": "v",
        "name": "Calibre-Web Automated"
    }
}

def get_latest_upstream_release(repo):
    url = f"https://api.github.com/repos/{repo}/releases/latest"
    req = urllib.request.Request(url, headers=HEADERS)
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            data = json.load(resp)
            return {
                "tag": data.get("tag_name", ""),
                "name": data.get("name") or data.get("tag_name", ""),
                "published_at": data.get("published_at", "")
            }
    except Exception as e:
        print(f"Warning: Could not fetch latest release for {repo}: {e}", file=sys.stderr)
        return None

def normalize_version(tag, prefix="v"):
    if tag.startswith(prefix):
        return tag[len(prefix):]
    return tag

def read_current_version(addon_dir):
    config_path = os.path.join(addon_dir, "config.yaml")
    if not os.path.exists(config_path):
        return None
    with open(config_path, "r", encoding="utf-8") as f:
        content = f.read()
    m = re.search(r'^version:\s*["\']?([^"\'\n]+)["\']?', content, re.MULTILINE)
    return m.group(1).strip() if m else None

def update_config_yaml(addon_dir, new_version):
    config_path = os.path.join(addon_dir, "config.yaml")
    with open(config_path, "r", encoding="utf-8") as f:
        content = f.read()
    new_content = re.sub(
        r'^version:\s*["\']?[^"\'\n]+["\']?',
        f'version: "{new_version}"',
        content,
        flags=re.MULTILINE
    )
    with open(config_path, "w", encoding="utf-8") as f:
        f.write(new_content)

def update_dockerfile(addon_dir, arg_name, new_version):
    dockerfile_path = os.path.join(addon_dir, "Dockerfile")
    if not os.path.exists(dockerfile_path):
        return
    with open(dockerfile_path, "r", encoding="utf-8") as f:
        content = f.read()
    new_content = re.sub(
        rf'ARG\s+{arg_name}=[^\s\n]+',
        f'ARG {arg_name}={new_version}',
        content
    )
    with open(dockerfile_path, "w", encoding="utf-8") as f:
        f.write(new_content)

def update_changelog(addon_dir, new_version, release_info):
    changelog_path = os.path.join(addon_dir, "CHANGELOG.md")
    if not os.path.exists(changelog_path):
        return
    today = datetime.now().strftime("%Y-%m-%d")
    name = release_info.get("name") or new_version
    entry = f"\n## [{new_version}] - {today}\n\n- Automated update to upstream release {release_info.get('tag')} ({name}).\n"

    with open(changelog_path, "r", encoding="utf-8") as f:
        content = f.read()

    # Insert after first header
    idx = content.find("# Changelog")
    if idx != -1:
        end_idx = content.find("\n", idx)
        new_content = content[:end_idx] + "\n" + entry + content[end_idx:]
    else:
        new_content = entry + "\n" + content

    with open(changelog_path, "w", encoding="utf-8") as f:
        f.write(new_content)

def parse_semver_tuple(v_str):
    parts = re.split(r'[-+.]', v_str)
    res = []
    for p in parts:
        if p.isdigit():
            res.append(int(p))
        else:
            res.append(p)
    return tuple(res)

def is_newer_version(new_v, curr_v):
    if new_v == curr_v:
        return False
    try:
        return parse_semver_tuple(new_v) > parse_semver_tuple(curr_v)
    except:
        return new_v != curr_v

def main():
    root_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    updated = []

    print(f"Scanning upstream releases for add-ons in {root_dir}...")
    for folder, cfg in ADDONS.items():
        addon_dir = os.path.join(root_dir, folder)
        if not os.path.exists(addon_dir):
            continue

        curr_ver = read_current_version(addon_dir)
        if not curr_ver:
            print(f"[{folder}] No version in config.yaml, skipping.")
            continue

        rel = get_latest_upstream_release(cfg["repo"])
        if not rel or not rel.get("tag"):
            print(f"[{folder}] No release info for {cfg['repo']}.")
            continue

        upstream_ver = normalize_version(rel["tag"], cfg.get("tag_prefix", "v"))

        # If the add-on uses upstream versioning (e.g. crosspoint-sync):
        # Check if upstream version is strictly newer or different
        # Some add-ons (like bambuddy or calibre-web-automated) have wrapper versions like 1.3.11,
        # but if upstream releases a new tag, we want to know.
        print(f"[{folder}] Current: {curr_ver} | Upstream latest: {upstream_ver} ({rel['tag']})")

        # For crosspoint-sync, sleep-dashboard, gramps-web-mcp or add-ons where add-on version tracks upstream:
        if folder in ["crosspoint-sync", "openoms", "sleep-dashboard", "gramps-web-mcp"]:
            if is_newer_version(upstream_ver, curr_ver):
                print(f"==> Updating {folder} to {upstream_ver}...")
                update_config_yaml(addon_dir, upstream_ver)
                if cfg.get("dockerfile_arg"):
                    update_dockerfile(addon_dir, cfg["dockerfile_arg"], upstream_ver)
                update_changelog(addon_dir, upstream_ver, rel)
                updated.append(f"{folder} to {upstream_ver}")
        else:
            # For wrapper-versioned add-ons (like bambuddy 1.3.11 for upstream 1.3.2):
            # If CHANGELOG does not mention this upstream tag yet:
            changelog_path = os.path.join(addon_dir, "CHANGELOG.md")
            has_tag = False
            if os.path.exists(changelog_path):
                with open(changelog_path, "r", encoding="utf-8") as f:
                    has_tag = rel["tag"] in f.read()

            if not has_tag:
                # Bump patch of curr_ver
                parts = curr_ver.split(".")
                if len(parts) == 3 and parts[2].isdigit():
                    next_ver = f"{parts[0]}.{parts[1]}.{int(parts[2]) + 1}"
                else:
                    next_ver = f"{curr_ver}.1"

                print(f"==> Upstream {rel['tag']} not in changelog! Bumping {folder} to {next_ver}...")
                update_config_yaml(addon_dir, next_ver)
                if cfg.get("dockerfile_arg"):
                    update_dockerfile(addon_dir, cfg["dockerfile_arg"], upstream_ver)
                update_changelog(addon_dir, next_ver, rel)
                updated.append(f"{folder} to {next_ver} (upstream {rel['tag']})")

    if updated:
        print(f"\nSuccessfully updated {len(updated)} add-on(s): {', '.join(updated)}")
        # Write to GITHUB_OUTPUT if available
        gh_output = os.environ.get("GITHUB_OUTPUT")
        if gh_output:
            with open(gh_output, "a", encoding="utf-8") as f:
                f.write(f"updated=true\n")
                f.write(f"summary={', '.join(updated)}\n")
    else:
        print("\nAll add-ons are up to date.")
        gh_output = os.environ.get("GITHUB_OUTPUT")
        if gh_output:
            with open(gh_output, "a", encoding="utf-8") as f:
                f.write("updated=false\n")

if __name__ == "__main__":
    main()
