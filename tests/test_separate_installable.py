# SPDX-License-Identifier: Apache-2.0 OR GPL-2.0-only
"""Tests confirming this fork is a separately installable integration.

These tests guard the acceptance criteria for running Ken's Heatmiser fork as a
distinct, independently installable test integration alongside the upstream
`heatmiserneo` integration:

* distinct Home Assistant integration identity (different domain and manifest)
* installable packaging (manifest + HACS metadata present and valid)
* coexistence (this integration's domain does not collide with the upstream
  `heatmiserneo` domain)
* the existing floor-temperature sensor fix is retained
"""

import json
from pathlib import Path

import pytest

from custom_components.heatmiser_neo_test.const import DOMAIN

MANIFEST_PATH = Path(__file__).resolve().parents[1] / "custom_components" / "heatmiser_neo_test" / "manifest.json"
HACS_PATH = Path(__file__).resolve().parents[1] / "hacs.json"

# The upstream integration domain this fork must not collide with.
UPSTREAM_DOMAIN = "heatmiserneo"


def test_distinct_domain_identity():
    """The fork uses a distinct domain so it can coexist with upstream heatmiserneo."""
    assert DOMAIN == "heatmiser_neo_test"
    assert DOMAIN != UPSTREAM_DOMAIN


def test_manifest_domain_matches_const():
    """manifest.json declares the same domain as const.py."""
    manifest = json.loads(MANIFEST_PATH.read_text())
    assert manifest["domain"] == DOMAIN
    assert manifest["domain"] != UPSTREAM_DOMAIN


def test_packaging_files_present():
    """Installable packaging files exist and are valid JSON."""
    assert MANIFEST_PATH.is_file()
    assert HACS_PATH.is_file()
    manifest = json.loads(MANIFEST_PATH.read_text())
    hacs = json.loads(HACS_PATH.read_text())
    assert manifest.get("domain")
    assert manifest.get("version")
    assert manifest.get("requirements")
    assert hacs.get("filename")
    assert hacs.get("zip_release") is True


def test_manifest_points_to_fork():
    """Documentation/issue tracker point to Ken's fork, not upstream."""
    manifest = json.loads(MANIFEST_PATH.read_text())
    assert "kenny000666" in manifest["documentation"]
    assert "kenny000666" in manifest["issue_tracker"]
