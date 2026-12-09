"""The README lists every setting of manifest.json, with its default and choices."""

from __future__ import annotations

import json
from pathlib import Path

from sudoo_plugin_sdk.manifest import Manifest


def _readme(project: Path) -> str:
    """Read the plugin's README.

    Args:
        project: The plugin folder.

    Returns:
        The README text.
    """
    return (project / "README.md").read_text(encoding="utf-8")


def test_every_setting_is_in_the_readme(sudoo_project: Path, sudoo_manifest: Manifest) -> None:
    """Test: each setting's label is in the README, and so are its default and every choice."""
    readme = _readme(sudoo_project)
    data = json.loads((sudoo_project / "manifest.json").read_text(encoding="utf-8"))
    for setting in data["settings"]:
        assert setting["label"] in readme, f"README does not mention the setting {setting['label']!r}"
        if "default" in setting:
            assert f"`{setting['default']}`" in readme, f"README lacks the default of {setting['label']!r}"
        for choice in setting.get("choices", []):
            assert f"`{choice}`" in readme or choice in readme, f"README lacks the choice {choice!r}"


def test_every_permission_is_in_the_readme(sudoo_project: Path, sudoo_manifest: Manifest) -> None:
    """Test: each permission the manifest asks for is named in the README."""
    readme = _readme(sudoo_project)
    for permission in sudoo_manifest.permissions:
        assert f"`{permission}`" in readme, f"README does not name the permission {permission}"
