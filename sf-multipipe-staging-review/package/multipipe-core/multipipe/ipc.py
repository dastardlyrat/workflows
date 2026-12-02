"""Authenticated local multiprocessing byte transports; never pickle a peer."""

from __future__ import annotations

from dataclasses import dataclass
from multiprocessing.connection import Client, Listener
import os

from .wire import MAX_WIRE, Packet, decode, encode


class PipeConfigurationError(ValueError):
    pass


@dataclass(frozen=True)
class Endpoint:
    family: str
    address: object
    authkey: bytes

    def validate(self) -> None:
        if self.family not in ("AF_UNIX", "AF_PIPE", "AF_INET"):
            raise PipeConfigurationError("unsupported endpoint family")
        if not isinstance(self.authkey, bytes) or len(self.authkey) < 24:
            raise PipeConfigurationError("explicit authentication key of at least 24 bytes required")
        if self.family == "AF_UNIX":
            if os.name == "nt" or not isinstance(self.address, str) or not self.address.startswith("/"):
                raise PipeConfigurationError("AF_UNIX requires absolute Unix path on a POSIX host")
        if self.family == "AF_PIPE":
            if os.name != "nt" or not isinstance(self.address, str) or not self.address.startswith("\\\\.\\pipe\\"):
                raise PipeConfigurationError("AF_PIPE requires local Windows named-pipe path")
        if self.family == "AF_INET":
            if not isinstance(self.address, tuple) or len(self.address) != 2:
                raise PipeConfigurationError("AF_INET requires (host,port)")
            host, port = self.address
            if host != "127.0.0.1" or type(port) is not int or not 0 <= port <= 65535:
                raise PipeConfigurationError("only explicit IPv4 loopback allowed; use protected tunnels for remote access")


class Receiver:
    def __init__(self, endpoint: Endpoint):
        endpoint.validate()
        self.endpoint = endpoint
        self.listener = Listener(address=endpoint.address, family=endpoint.family, authkey=endpoint.authkey)

    @property
    def address(self):
        return self.listener.address

    def receive_one(self) -> Packet:
        """Accept only one verified packet. Caller decides what, if anything, to do."""
        connection = self.listener.accept()
        try:
            return decode(connection.recv_bytes(maxlength=MAX_WIRE))
        finally:
            connection.close()

    def close(self) -> None:
        self.listener.close()

    def __enter__(self):
        return self

    def __exit__(self, *_):
        self.close()


def send_one(endpoint: Endpoint, packet: Packet) -> None:
    endpoint.validate()
    data = encode(packet)
    connection = Client(address=endpoint.address, family=endpoint.family, authkey=endpoint.authkey)
    try:
        connection.send_bytes(data)  # NEVER use send()/recv(): those are pickle-capable.
    finally:
        connection.close()
