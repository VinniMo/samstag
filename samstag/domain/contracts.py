"""Typed contracts at the boundaries of the collection domain.

The application still exposes dictionaries to adapters, storage and Flask.
These immutable objects validate and defensively copy those dictionaries at
the domain boundaries without changing their serialized representation.
"""
from __future__ import annotations

from copy import deepcopy
from dataclasses import dataclass
from types import MappingProxyType
from typing import Any, Iterable, Mapping


class ContractError(ValueError):
    """Raised when a value cannot satisfy a domain data contract."""


_TEXT_FIELDS = {
    "id", "title", "date", "time", "end_date", "start_at", "end_at",
    "location", "address", "municipality", "category", "subcategory",
    "description", "image", "price", "url", "evidence_url", "source_url",
    "source_event_key", "checked_at", "venue_id", "event_kind",
    "event_status", "time_role", "start_evidence_url", "address_proof",
}


def _copy_mapping(value: Mapping[str, Any], label: str) -> dict[str, Any]:
    if not isinstance(value, Mapping):
        raise ContractError(f"{label} doit être un objet clé-valeur.")
    if any(not isinstance(key, str) for key in value):
        raise ContractError(f"Toutes les clés de {label} doivent être textuelles.")
    return deepcopy(dict(value))


def _evidence_urls(value: Iterable[str]) -> tuple[str, ...]:
    if isinstance(value, (str, bytes)):
        raise ContractError("evidence_urls doit être une liste d'URL.")
    try:
        urls = tuple(value)
    except TypeError as exc:
        raise ContractError("evidence_urls doit être une liste d'URL.") from exc
    if any(not isinstance(url, str) for url in urls):
        raise ContractError("Chaque preuve doit être une chaîne de caractères.")
    return urls


@dataclass(frozen=True)
class RawEvent:
    """Adapter output preserved verbatim after structural validation."""

    _values: Mapping[str, Any]

    @classmethod
    def from_mapping(cls, value: Mapping[str, Any]) -> "RawEvent":
        values = _copy_mapping(value, "l'événement brut")
        for field in _TEXT_FIELDS.intersection(values):
            field_value = values[field]
            if field_value is not None and not isinstance(field_value, str):
                raise ContractError(f"Le champ {field} doit être textuel ou nul.")
        return cls(MappingProxyType(values))

    def to_dict(self) -> dict[str, Any]:
        return deepcopy(dict(self._values))


_DECISION_STATUSES = {
    "candidate", "review", "excluded", "approved", "superseded", "withdrawn",
}


@dataclass(frozen=True)
class QualityDecision:
    """A quality status and reason attached to one raw occurrence."""

    event: RawEvent
    status: str
    reason: str
    evidence_urls: tuple[str, ...] | None = None

    def __post_init__(self) -> None:
        if self.status not in _DECISION_STATUSES:
            raise ContractError(f"Statut qualité inconnu : {self.status!r}.")
        if not isinstance(self.reason, str):
            raise ContractError("Le motif qualité doit être textuel.")
        if self.evidence_urls is not None:
            object.__setattr__(self, "evidence_urls", _evidence_urls(self.evidence_urls))

    @classmethod
    def from_mapping(cls, value: Mapping[str, Any]) -> "QualityDecision":
        values = _copy_mapping(value, "la décision qualité")
        try:
            event = RawEvent.from_mapping(values["event"])
            status = values["status"]
            reason = values["reason"]
        except KeyError as exc:
            raise ContractError(f"Champ de décision manquant : {exc.args[0]}.") from exc
        evidence = values.get("evidence_urls") if "evidence_urls" in values else None
        return cls(event=event, status=status, reason=reason,
                   evidence_urls=None if evidence is None else _evidence_urls(evidence))

    def to_dict(self) -> dict[str, Any]:
        result = {"event": self.event.to_dict(), "status": self.status, "reason": self.reason}
        if self.evidence_urls is not None:
            result["evidence_urls"] = list(self.evidence_urls)
        return result


@dataclass(frozen=True)
class PublicOccurrence:
    """Public event payload plus its retained evidence URLs."""

    event: RawEvent
    evidence_urls: tuple[str, ...]

    def __post_init__(self) -> None:
        event_id = self.event.to_dict().get("id")
        if not isinstance(event_id, str) or not event_id:
            raise ContractError("Une occurrence publique doit avoir un identifiant.")
        object.__setattr__(self, "evidence_urls", _evidence_urls(self.evidence_urls))

    @classmethod
    def from_parts(cls, event: Mapping[str, Any] | RawEvent,
                   evidence_urls: Iterable[str]) -> "PublicOccurrence":
        raw_event = event if isinstance(event, RawEvent) else RawEvent.from_mapping(event)
        return cls(event=raw_event, evidence_urls=_evidence_urls(evidence_urls))

    def to_dict(self) -> dict[str, Any]:
        return {**self.event.to_dict(), "evidence_urls": list(self.evidence_urls)}
