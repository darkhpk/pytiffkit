from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True, slots=True)
class TiffTag:
    """Represent  a TIFF metadata tag."""

    id: int
    name: str
    value: Any