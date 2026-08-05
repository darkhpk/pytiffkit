from __future__ import annotations

from collections.abc import Iterator
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from pytiffkit import TiffTag

class TiffMetadata:
    """Represent metadata belonging to a TIFF page."""

    def __init__(self, tags: list[TiffTag]) -> None:
        self._tags = tuple(tags)

    def __iter__(self) -> Iterator[TiffTag]:
        return iter(self._tags)

    def __len__(self) -> int:
        return len(self._tags)

    def __contains__(self, name: object) -> bool:
        if not isinstance(name, str):
            return False

        normalized = name.casefold()

        return any(
            tag.name.casefold() == normalized for tag in self._tags
        )

    @property
    def x_resolution(self) -> Any:
        return self.get("XResolution")

    @property
    def y_resolution(self) -> Any:
        return self.get("YResolution")

    @property
    def description(self) -> str | None:
        return self.get("ImageDescription")

    @property
    def software(self) -> str | None:
        return self.get("Software") or self.get_by_id(305)

    @property
    def artist(self) -> str | None:
        return self.get("Artist")

    @property
    def copyright(self) -> str | None:
        return self.get("Copyright")

    def get_by_id(self, tag_id: int, default: Any = None) -> Any:
        for tag in self._tags:
            if tag.id == tag_id:
                return tag.value

        return default

    def get(self, name: str, default: Any = None) -> Any:
        for tag in self._tags:
            if tag.name.casefold() == name.casefold():
                return tag.value

        return default
    