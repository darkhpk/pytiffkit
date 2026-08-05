from pathlib import Path

from PIL import Image, TiffImagePlugin

from pytiffkit import TiffDocument, TiffMetadata, TiffTag


def test_metadata_lookup():
    metadata = TiffMetadata(
        [
            TiffTag(
                id=305,
                name="Software",
                value="PyTiffKit"
            ),
        ]
    )

    assert metadata.get("Software") == "PyTiffKit"

def test_metadata_lookup_case_insensitive():
    metadata = TiffMetadata(
        [
            TiffTag(
                id=305,
                name="Software",
                value="PyTiffKit"
            ),
        ]
    )

    assert metadata.get("software") == "PyTiffKit"
    assert metadata.get("Software") == "PyTiffKit"

def test_metadata_missing_value():
    metadata = TiffMetadata([])

    assert metadata.get("Artist") is None

def test_metadata_default_value():
    metadata = TiffMetadata([])

    assert metadata.get(
        "Artist",
        "Unknown"
    ) == "Unknown"

def test_metadata_lookup_by_id():
    metadata = TiffMetadata(
        [
            TiffTag(
                id = 256,
                name = "ImageWidth",
                value = 1920
            ),
        ]
    )

    assert metadata.get_by_id(256) == 1920

def test_read_metadata_from_tiff(tmp_path: Path) -> None:
    file_path = tmp_path / "metadata.tif"

    metadata = TiffImagePlugin.ImageFileDirectory_v2()

    metadata[305] = "PyTiffKit Test"

    image = Image.new(
        "RGB",
        (640, 480)
    )

    image.save(file_path, format="TIFF", tiffinfo=metadata)

    with TiffDocument.open(file_path) as document:
        page = document.pages[0]

        assert page.metadata.software == "PyTiffKit Test"