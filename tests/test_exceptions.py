from pathlib import Path

import pytest
from PIL import Image

from pytiffkit import (
    InvalidTiffError,
    TiffDocument,
    TiffFileNotFoundError,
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
