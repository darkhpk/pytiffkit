from pathlib import Path

from PIL import Image, TiffTags, UnidentifiedImageError

from pytiffkit.exceptions import InvalidTiffError, UnsupportedFormatError
from pytiffkit.metadata import TiffMetadata, TiffTag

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

def read_metadata(image: Image.Image) -> TiffMetadata:
    """Extract TIFF metadata from a Pillow image"""

    tags: list[TiffTag] = []

    tag_data = getattr(image, "tag_v2", None)

    if tag_data is None:
        return TiffMetadata(tags)

    for tag_id, value in tag_data.items():
        tag_info = TiffTags.TAGS_V2.get(tag_id)

        if tag_info is not None:
            name = tag_info.name
        else:
            name = f"UnkownTag{tag_id}"

        tags.append(
            TiffTag(
                id=tag_id,
                name=name,
                value=value
            )
        )

    return TiffMetadata(tags)