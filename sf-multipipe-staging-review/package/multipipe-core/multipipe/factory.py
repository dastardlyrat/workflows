"""A type-based factory for capability-limited, composable transport holons."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Callable

from .ipc import Endpoint, Receiver
from .spool import FileSpool


@dataclass(frozen=True)
class HolonSpec:
    name: str
    roles: frozenset[str]
    capabilities: frozenset[str]
    boundary: str


class Factory:
    def __init__(self):
        self._constructors: dict[str, Callable[..., object]] = {}

    def register(self, name: str, constructor: Callable[..., object]) -> None:
        if not name or name in self._constructors:
            raise ValueError("factory name empty or already registered")
        self._constructors[name] = constructor

    def build(self, name: str, **kwargs):
        if name not in self._constructors:
            raise KeyError(f"unknown transport: {name}")
        return self._constructors[name](**kwargs)

    def names(self):
        return tuple(sorted(self._constructors))


def default_factory() -> Factory:
    factory = Factory()
    factory.register("spool", FileSpool)
    factory.register("ipc_receiver", Receiver)
    factory.register("ipc_endpoint", Endpoint)
    return factory


TRANSPORT_HOLON = HolonSpec(
    name="multipipe.transport",
    roles=frozenset({"ENGINE", "FACTORY", "SERVICE", "ADAPTER", "WRAPPER"}),
    capabilities=frozenset({"transport", "integrity_check", "enumerate", "manual_intake"}),
    boundary="Bytes and verification only; no identity proof, research truth, board admission or execution",
)
