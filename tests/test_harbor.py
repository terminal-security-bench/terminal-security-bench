"""Tests for tsb.harbor entrypoint patching."""
from __future__ import annotations

import os
import sys
import types

from tsb import harbor


def test_harbor_main_applies_patches_and_invokes_harbor_app(monkeypatch):
    calls: list[str] = []
    monkeypatch.setattr(harbor.limits, "apply", lambda: calls.append("limits"))
    monkeypatch.setattr(harbor.build_context, "apply", lambda: calls.append("build_context"))
    monkeypatch.delenv("LITELLM_MODE", raising=False)
    monkeypatch.setattr(sys, "argv", ["tsb.harbor", "run", "--help"])

    received: dict[str, object] = {}
    fake_main = types.ModuleType("harbor.cli.main")

    def _app(*, args, prog_name):
        received["args"] = args
        received["prog_name"] = prog_name

    fake_main.app = _app
    fake_cli = types.ModuleType("harbor.cli")
    fake_cli.main = fake_main
    fake_harbor = types.ModuleType("harbor")
    fake_harbor.cli = fake_cli
    monkeypatch.setitem(sys.modules, "harbor", fake_harbor)
    monkeypatch.setitem(sys.modules, "harbor.cli", fake_cli)
    monkeypatch.setitem(sys.modules, "harbor.cli.main", fake_main)

    harbor.main()
    assert calls == ["limits", "build_context"]
    assert os.environ["LITELLM_MODE"] == "PRODUCTION"
    assert received == {"args": ["run", "--help"], "prog_name": "harbor"}
