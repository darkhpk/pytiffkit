from __future__ import annotations

from PIL import Image


class TiffImage:
    """Represents an image extracted from TIFF page"""

    def __init__(self, image: Image.Image) -> None:
        self._image = image

    @property
    def width(self) -> int:
        return self._image.width

    @property
    def height(self) -> int:
        return self._image.height

    @property
    def size(self) -> tuple[int, int]:
        return self._image.size

    @property
    def mode(self) -> str:
        return self._image.mode

    def compression(self) -> None:
        pass

    def dpi(self) -> None:
        pass

    def quality(self) -> None:
        pass

    def metadata(self) -> None:
        pass

    def convert(self, mode: str) -> TiffImage:
        return TiffImage(self._image.convert(mode))

    def crop(
        self, 
        left: float,
        top: float,
        right: float,
        bottom: float
    ) -> TiffImage:
        return TiffImage(self._image.crop((left, top, right, bottom)))

    def rotate(self, degree: float) -> TiffImage:
        return TiffImage(self._image.rotate(degree))

    def resize(self, size: tuple[int, int]) -> TiffImage:
        return TiffImage(self._image.resize(size))

    def copy(self) -> TiffImage:
        return TiffImage(
            self._image.copy()
        )

    def save(self, path: str) -> None:
        self._image.save(path)