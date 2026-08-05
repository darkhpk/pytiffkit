from __future__ import annotations

from pathlib import Path
from types import TracebackType
from typing import Self

from PIL import Image, TiffImagePlugin

from pytiffkit._backend.pillow import open_tiff
from pytiffkit.exceptions import (
    CloseDocumentError,
    TiffFileNotFoundError,
    TiffPageIndexError,
)
from pytiffkit.page import TiffPageCollection
from pytiffkit.types import PathInput


class TiffDocument:
    """Represents an opened TIFF Image"""

    def __init__(self, path: Path, image: Image.Image) -> None:
        self._path = path
        self._image = image
        self._pages = TiffPageCollection(self)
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
    def pages(self) -> TiffPageCollection:
        """Return the document page collection"""
        self._ensure_document_open()
        return self._pages

    @property
    def page_count(self) -> int:
        """Return the page count in the TIFF"""
        self._ensure_document_open()
        return self._page_count

    @property
    def is_multipage(self) -> bool:
        """Return whether the TIFF contains multiple pages"""
        self._ensure_document_open()
        return self._page_count > 1

    @property
    def format(self) -> str:
        """Return the format detected"""
        return self._format

    @property
    def closed(self) -> bool:
        """Return whether the document is closed"""
        return self._closed

    def _ensure_document_open(self) -> None:
        if self._closed:
            raise CloseDocumentError(
                "Cannot access this page because the TIFF document is closed."
            )

    def _copy_frame(self, index: int) -> Image.Image:
        """Return an independent copy of a TIFF frame."""

        if self.closed:
            raise CloseDocumentError(
                "Cannot copy a page after the TIFF document is closed."
            )

        if index < 0 or index >= self.page_count:
            raise TiffPageIndexError(
                f"Page index {index} is outside the valid range "
                f"0 to {self.page_count - 1}"
            )

        self._image.seek(index)
        return self._image.copy()

    def _copy_frame_tiffinfo(self, index: int) -> TiffImagePlugin.ImageFileDirectory_v2:
        """Copy the raw TIFF tags belonging to one frame"""
        if self.closed:
            raise CloseDocumentError(
                "Cannot access metadata after the document is closed."
            )

        if index < 0 or index >= self.page_count:
            raise TiffPageIndexError(
                f"Page index {index} is outside the valid range "
                f"0 to {self.page_count - 1}."
            )

        self._image.seek(index)

        output = TiffImagePlugin.ImageFileDirectory_v2()
        tag_data = getattr(self._image, "tag_v2", None)

        if tag_data is None:
            return output

        for tag_id, value in tag_data.items():
            output[tag_id] = value

        return output

    def _get_frame(self, index: int) -> Image.Image:
        """Select and return a TIFF frame"""

        if self._closed:
            raise CloseDocumentError(
                "Cannot access TIFF frames after the document is closed."
            )

        if index < 0 or index >= self.page_count:
            raise TiffPageIndexError(
                f"Page index {index} is outside the valid range "
                f"0 to {self.page_count - 1}"
            )

        self._image.seek(index)
        return self._image.copy()

    def extract_page(
        self,
        index: int,
        destination: PathInput,
        *,
        overwrite: bool = False
    ) -> Path:
        """Extract one page into an individual TIFF file"""

        return self.pages[index].save(
            destination,
            overwrite=overwrite
        )

    def close(self) -> None:
        """This function closes the TIFF image"""
        if self._closed:
            return

        self._image.close()
        self._closed = True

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
