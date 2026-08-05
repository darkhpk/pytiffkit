from __future__ import annotations

from collections.abc import Iterator, Sequence
from pathlib import Path
from typing import TYPE_CHECKING, overload

from pytiffkit._backend.pillow import read_metadata, save_tiff_page
from pytiffkit._internal.paths import prepare_output_path
from pytiffkit.exceptions import (
    CloseDocumentError,
    TiffPageIndexError,
)
from pytiffkit.image import TiffImage
from pytiffkit.types import PathInput

if TYPE_CHECKING:
    from pytiffkit import TiffMetadata
    from pytiffkit.document import TiffDocument
    

class TiffPage:
    """Represent one page inside a TIFF document"""

    def __init__(
        self,
        document: TiffDocument,
        index: int,
    ) -> None:
        self._document = document
        self._index = index

    @property
    def index(self) -> int:
        """Return the zero-based page index"""
        return self._index

    @property
    def number(self) -> int:
        """Return the human-friendly one-based page number"""
        return self._index + 1

    @property
    def width(self) -> int:
        """Return the page width in pixels"""
        self._ensure_document_open()

        image = self._get_image()
        return image.width

    @property
    def height(self) -> int:
        """Return the page height in pixels"""
        self._ensure_document_open()

        image = self._get_image()
        return image.height

    @property
    def size(self) -> tuple[int, int]:
        """Return the page size as width and height"""
        self._ensure_document_open()

        return self.width, self.height

    @property
    def metadata(self) -> TiffMetadata:
        """Return metadata associated with this page"""
        self._ensure_document_open()

        image = self._document._image
        image.seek(self._index)
        
        return read_metadata(image)

    @property
    def mode(self) -> str:
        """Return the Pillow color mode of the page"""
        self._ensure_document_open()

        image = self._get_image()
        return image.mode

    @property
    def image(self) -> TiffImage:
        image = self._get_image()

        return TiffImage(
            image.copy()
        )

    def save(
        self,
        destination: PathInput,
        *,
        overwrite: bool = False,
    ) -> Path:
        """Save this page as an independent TIFF file"""
        output_path = prepare_output_path(
            destination,
            overwrite=overwrite
        )

        image = self._document._copy_frame(self.index)
        tiffinfo = self._document._copy_frame_tiffinfo(self.index)

        try:
            save_tiff_page(
                image,
                output_path,
                tiffinfo=tiffinfo
            )
        finally:
            image.close()

        return output_path

    def _ensure_document_open(self) -> None:
        if self._document.closed:
            raise CloseDocumentError(
                "Cannot access this page because the TIFF document is closed."
            )

    def _get_image(self):
        if self._document.closed:
            raise CloseDocumentError(
                "Cannot access a page after the TIFF document is closed"
            )

        return self._document._get_frame(self._index)

    def __repr__(self) -> str:
        return f"{type(self).__name__}(index={self.index}, number={self.number})"


class TiffPageCollection(Sequence[TiffPage]):
    """Provide  sequence-style access to TIFF pages"""

    def __init__(self, document: TiffDocument) -> None:
        self._document = document

    def __len__(self) -> int:
        return self._document.page_count

    @overload
    def __getitem__(self, index: int) -> TiffPage: ...

    @overload
    def __getitem__(self, index: slice) -> list[TiffPage]: ...

    def __getitem__(self, index: int | slice) -> TiffPage | list[TiffPage]:
        if isinstance(index, slice):
            indexes = range(*index.indices(len(self)))

            return [TiffPage(self._document, page_index) for page_index in indexes]

        normalized_index = index

        if normalized_index < 0:
            normalized_index += len(self)

        if normalized_index < 0 or normalized_index >= len(self):
            raise TiffPageIndexError(
                f"Page index {index} is outside the valid range 0 to {len(self) - 1}"
            )

        return TiffPage(
            document=self._document,
            index=normalized_index,
        )

    def __iter__(self) -> Iterator[TiffPage]:
        for index in range(len(self)):
            yield TiffPage(
                document=self._document,
                index=index,
            )
