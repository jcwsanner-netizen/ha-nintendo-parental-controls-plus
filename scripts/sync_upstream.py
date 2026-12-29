"""Refresh upstream's integration files and apply the Plus service authorization patch."""
from __future__ import annotations

import json
import urllib.request
from pathlib import Path

REPO = "theSiegs/ha-nintendo-parental"
BRANCH = "ha/core-dev-next-playing"
ROOT = Path(__file__).resolve().parents[1]
INTEGRATION = "custom_components/nintendo_parental_controls"


def get_json(url: str):
    request = urllib.request.Request(url, headers={"User-Agent": "ha-nintendo-parental-controls-plus-sync"})
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.load(response)


def get_text(url: str) -> str:
    request = urllib.request.Request(url, headers={"User-Agent": "ha-nintendo-parental-controls-plus-sync"})
    with urllib.request.urlopen(request, timeout=30) as response:
        return response.read().decode("utf-8")


def list_files(path: str) -> list[dict]:
    return get_json(f"https://api.github.com/repos/{REPO}/contents/{path}?ref={BRANCH}")


def main() -> None:
    paths = [item["path"] for item in list_files(INTEGRATION) if item["type"] == "file"]
    paths += [item["path"] for item in list_files(f"{INTEGRATION}/translations") if item["type"] == "file"]
    for path in paths:
        destination = ROOT / path
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(
            get_text(f"https://raw.githubusercontent.com/{REPO}/{BRANCH}/{path}"),
            encoding="utf-8",
        )

    manifest_path = ROOT / INTEGRATION / "manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    manifest.update({
        "name": "Nintendo Switch Parental Controls Plus",
        "documentation": "https://github.com/jcwsanner-netizen/ha-nintendo-parental-controls-plus",
        "issue_tracker": "https://github.com/jcwsanner-netizen/ha-nintendo-parental-controls-plus/issues",
        "version": "2026.12.0.1",
    })
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")

    services = ROOT / INTEGRATION / "services.py"
    source = services.read_text(encoding="utf-8")
    for service_name, function_name in (
        ("ADD_BONUS_TIME", "async_add_bonus_time"),
        ("CANCEL_BONUS_TIME", "async_cancel_bonus_time"),
    ):
        old = (
            "service.async_register_admin_service(\n        hass,\n        DOMAIN,\n"
            f"        NintendoParentalService.{service_name},\n        {function_name},"
        )
        new = (
            "hass.services.async_register(\n        domain=DOMAIN,\n"
            f"        service=NintendoParentalService.{service_name},\n"
            f"        service_func={function_name},"
        )
        if old not in source:
            raise RuntimeError(f"Upstream no longer has expected admin registration for {service_name}")
        source = source.replace(old, new, 1)
        marker = source.index(new)
        closing = source.index("    )", marker)
        block = source[marker:closing]
        if "probatio.Schema(" not in block:
            raise RuntimeError(f"Schema not found for {service_name}")
        source = source[:marker] + block.replace("probatio.Schema(", "schema=probatio.Schema(", 1) + source[closing:]

    source = source.replace(
        "    # Admin only, like the other actions that change settings: a non-admin\n"
        "    # user (a child's own login) must not be able to grant play time.\n"
        "    # Automations and integrations call without a user and still pass.",
        "    # Plus fork: add/cancel bonus time are available to non-admin users.\n"
        "    # Other settings-changing services remain administrator-only.",
    )
    services.write_text(source, encoding="utf-8")
    print(f"Synced {len(paths)} files from {REPO}@{BRANCH}; Plus service patch applied.")


if __name__ == "__main__":
    main()
