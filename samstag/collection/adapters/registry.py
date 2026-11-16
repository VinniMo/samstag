"""Explicit dispatch from configured source identifiers to adapter families."""
from __future__ import annotations

from importlib import import_module
from typing import Callable

from ..registry import source_for


Adapter = Callable[[str, object, Callable[[str], str]], object]


def _targets(source_ids: tuple[str, ...], target: str) -> dict[str, str]:
    return {source_id: target for source_id in source_ids}


ADAPTER_TARGETS: dict[str, str] = {
    **_targets(
        ("SRC_L001", "SRC_L002", "SRC_L003", "SRC_L006", "SRC_L007", "SRC_E006"),
        "samstag.collection.adapters.venues:collect_venue",
    ),
    **_targets(
        (
            "SRC_L004", "SRC_L005", "SRC_N001", "S020", "SRC_E002", "SRC_E005",
            "SRC_L028", "SRC_E014", "SRC_L019", "SRC_L029", "SRC_L023", "SRC_E007",
        ),
        "samstag.collection.adapters.expanded:collect_expanded",
    ),
    **_targets(
        ("SRC_L009", "SRC_N019", "SRC_B008", "SRC_B019", "SRC_L018"),
        "samstag.collection.adapters.programme:collect_programme",
    ),
    **_targets(
        ("SRC_E001", "SRC_B001", "SRC_B002", "SRC_B006"),
        "samstag.collection.adapters.bars:collect_bar",
    ),
    **_targets(
        ("SRC_B007", "SRC_B023"),
        "samstag.collection.adapters.hango:collect_hango",
    ),
}


def adapter_for_source_id(source_id: str) -> Adapter | None:
    """Resolve at call time so tests and runtime instrumentation can patch adapters."""
    target = ADAPTER_TARGETS.get(source_id)
    if target is None:
        return None
    module_name, attribute = target.split(":", 1)
    return getattr(import_module(module_name), attribute)


def adapter_for(url: str) -> Adapter | None:
    """Return the configured specialized adapter for a source URL, if any."""
    source = source_for(url)
    return adapter_for_source_id(source["id"]) if source else None
