from pathlib import Path

import pytest
from PIL import Image

from pytiffkit import (
    CloseDocumentError,
    InvalidTiffError,
    TiffDocument,
    TiffFileNotFoundError,
    TiffOutputExistsError,
    TiffPageIndexError,
    UnsupportedFormatError,
)


def test_missing_file_error(tmp_path: Path) -> None:
    missing_file = tmp_path / "missing.tif"

    with pytest.raises(TiffFileNotFoundError, match="does not exist"):
        TiffDocument.open(missing_file)


def test_non_tiff_image(tmp_path: Path) -> None:
    file_path = tmp_path / "non-tiff-image.tif"

    Image.new("RGB", (100, 100)).save(file_path, format="PNG")

    with pytest.raises(UnsupportedFormatError, match="detected PNG"):
        TiffDocument.open(file_path)


def test_corrupted_image(tmp_path: Path) -> None:
    file_path = tmp_path / "corrupted-image.tif"

    file_path.write_bytes(b"This is not a TIFF file")

    with pytest.raises(InvalidTiffError):
        TiffDocument.open(file_path)


def test_invalid_page_index(tmp_path: Path) -> None:
    file_path = tmp_path / "single.tif"

    Image.new("RGB", (100, 100)).save(file_path, format="TIFF")

    with TiffDocument.open(file_path) as document, pytest.raises(TiffPageIndexError):
        _ = document.pages[1]


def test_invalid_negative_page_index(tmp_path: Path) -> None:
    file_path = tmp_path / "single.tif"

    Image.new("RGB", (100, 100)).save(file_path, format="TIFF")

    with TiffDocument.open(file_path) as document, pytest.raises(TiffPageIndexError):
        _ = document.pages[-2]


def test_page_pixels_open_document(tmp_path: Path) -> None:
    file_path = tmp_path / "page.tif"

    Image.new("RGB", (100, 100)).save(file_path, format="TIFF")

    document = TiffDocument.open(file_path)
    page = document.pages[0]

    document.close()

    with pytest.raises(CloseDocumentError):
        _ = page.width

def test_page_save_does_not_overwrite_by_default(tmp_path: Path) -> None:
    source_path = tmp_path / "source.tif"
    output_path = tmp_path / "output.tif"

    Image.new("RGB", (100, 100)).save(
        source_path,
        format="TIFF",
    )

    output_path.write_bytes(b"existing content")

    with TiffDocument.open(source_path) as document, pytest.raises(TiffOutputExistsError):
            document.pages[0].save(output_path)

    assert output_path.read_bytes() == b"existing content"
