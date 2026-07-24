from __future__ import annotations

from pathlib import Path
from types import TracebackType
from typing import Self

from PIL import Image

from pytiffkit._backend.pillow import open_tiff
from pytiffkit.exceptions import TiffFileNotFoundError
from pytiffkit.types import PathInput


class TiffDocument:
    """Represents an opened TIFF Image"""

    def __init__(self, path: Path, image: Image.Image) -> None:
        self._path = path
        self._image = image
        self._page_count = getattr(image, "n_frames", 1)
        self._format = image.format or "TIFF"
        self._closed = False

    @classmethod
    def open(cls, path: PathInput) -> TiffDocument:
        """Open a TIFF image"""

        normalized_path = Path(path).expanduser()

        if not normalized_path.exists():
            raise TiffFileNotFoundError(f"TIFF file does not exist: {normalized_path}")

        if not normalized_path.is_file():
            raise IsADirectoryError(
                f"Expected a file, but received a directory: {normalized_path}"
            )

        image = open_tiff(normalized_path)

        return cls(path=normalized_path, image=image)

    @property
    def path(self) -> Path:
        """Return the document path"""
        return self._path

    @property
    def page_count(self) -> int:
        """Return the page count in the TIFF"""
        return self._page_count

    @property
    def is_multipage(self) -> bool:
        """Return whether the TIFF contains multiple pages"""
        return self._page_count > 1

    @property
    def format(self) -> str:
        """Return the format detected"""
        return self._format

    @property
    def closed(self) -> bool:
        """Return whether the document is closed"""
        return self._closed

    def close(self) -> None:
        """This function closes the TIFF image"""
        if self._closed:
            return

        self._image.close()
        self._close = True

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self,
        exception_type: type[BaseException] | None,
        exception: BaseException | None,
        traceback: TracebackType | None,
    ) -> None:
        self.close()

    def __len__(self) -> int:
        return self.page_count

    def __repr__(self) -> str:
        return (
            f"{type(self).__name__}("
            f"path={str(self.path)!r},"
            f"pages={self.page_count},"
            f"closed={self.closed}"
            f")"
        )
