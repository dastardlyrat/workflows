"""Explicit route selection. No automatic retry across uncertain delivery."""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from typing import Callable

from .wire import Packet


class DeliveryState(str, Enum):
    NEW = "new"
    LOCAL_PUBLISHED = "local_published"
    SEND_ATTEMPTED = "send_attempted"
    DELIVERY_UNKNOWN = "delivery_unknown"
    INTAKE_VERIFIED = "intake_verified"
    INCOMPLETE = "incomplete"
    QUARANTINED = "quarantined"


class TrustState(str, Enum):
    UNVERIFIED = "unverified"
    SHARED_KEY_PEER = "shared_key_peer"
    AUTHORITY_REVIEW_PENDING = "authority_review_pending"
    APPROVED = "approved"


class EpistemicState(str, Enum):
    UNASSESSED = "unassessed"
    UNKNOWN = "unknown"
    SUPPORTED = "supported"
    CONTRADICTED = "contradicted"


@dataclass(frozen=True)
class StateVector:
    delivery: DeliveryState = DeliveryState.NEW
    trust: TrustState = TrustState.UNVERIFIED
    epistemic: EpistemicState = EpistemicState.UNASSESSED


@dataclass(frozen=True)
class Route:
    name: str
    transport: str
    sender: Callable[[Packet], object]
    declared_scope: str


@dataclass(frozen=True)
class Submission:
    packet_id: str
    route: str
    state: DeliveryState
    detail: str


class Router:
    def __init__(self):
        self._routes: dict[str, Route] = {}

    def register(self, route: Route) -> None:
        if not route.name or route.name in self._routes or not callable(route.sender):
            raise ValueError("invalid or duplicate route")
        if route.transport not in ("spool", "ipc", "stdio"):
            raise ValueError("unsupported transport")
        self._routes[route.name] = route

    def inventory(self) -> tuple[dict[str, str], ...]:
        return tuple({"name": r.name, "transport": r.transport, "scope": r.declared_scope} for r in sorted(self._routes.values(), key=lambda x: x.name))

    def submit_once(self, name: str, packet: Packet) -> Submission:
        """Only explicitly named route. Never silently falls back or retries."""
        packet.validate()
        route = self._routes[name]
        try:
            route.sender(packet)
        except Exception as ex:
            # Even a raised exception may occur after remote receipt. No replay.
            return Submission(packet.packet_id, name, DeliveryState.DELIVERY_UNKNOWN, type(ex).__name__)
        state = DeliveryState.LOCAL_PUBLISHED if route.transport == "spool" else DeliveryState.SEND_ATTEMPTED
        return Submission(packet.packet_id, name, state, "No downstream consumption or admission asserted")
