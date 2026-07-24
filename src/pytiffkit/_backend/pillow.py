from pathlib import Path

from PIL import Image, UnidentifiedImageError

from pytiffkit.exceptions import InvalidTiffError, UnsupportedFormatError

TIFF_FORMATS = {"TIFF", "TIF", "tiff", "tif"}


def open_tiff(path: Path) -> Image.Image:
    """Open and validate a TIFF Image"""
    try:
        image = Image.open(path)
    except UnidentifiedImageError as error:
        raise InvalidTiffError(f"The file is not a readable image: {path}") from error
    except OSError as error:
        raise InvalidTiffError(f"The TIFF file could not be opened: {path}") from error

    if image.format not in TIFF_FORMATS:
        detected_format = image.format or "unknown"
        image.close()

        raise UnsupportedFormatError(
            f"Expected a TIFF file, but detected {detected_format}: path"
        )

    return image
