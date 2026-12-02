"""Size-bounded, length-prefixed opaque framing over supervised binary streams."""

from __future__ import annotations

import struct
from typing import BinaryIO

from .wire import MAX_WIRE, Packet, ValidationError, decode, encode


def _read_exact(stream: BinaryIO, count: int) -> bytes:
    chunks = []
    while count:
        chunk = stream.read(count)
        if not chunk:
            raise EOFError("incomplete frame")
        chunks.append(chunk)
        count -= len(chunk)
    return b"".join(chunks)


def write_frame(stream: BinaryIO, packet: Packet) -> None:
    data = encode(packet)
    stream.write(struct.pack(">I", len(data)) + data)
    stream.flush()


def read_frame(stream: BinaryIO) -> Packet:
    (length,) = struct.unpack(">I", _read_exact(stream, 4))
    if length > MAX_WIRE:
        raise ValidationError("oversized frame")
    return decode(_read_exact(stream, length))
