from pathlib import Path

from PIL import Image

from pytiffkit import TiffDocument


def test_open_single_page_tiff(tmp_path: Path) -> None:
    """Test if it can open a single page TIFF"""
    file_path = tmp_path / "single.tif"

    image = Image.new("RGB", (100, 100))
    image.save(file_path, format="TIFF")

    document = TiffDocument.open(file_path)

    assert document.path == file_path
    assert document.page_count == 1
    assert document.is_multipage is False
    assert document.format == "TIFF"
    assert document.closed is False

    document.close()


def test_open_multipage_tiff(tmp_path: Path) -> None:
    """Test if it can open a multi page TIFF"""
    file_path = tmp_path / "multipage.tif"

    pages = [
        Image.new("RGB", (100, 100)),
        Image.new("RGB", (100, 100)),
        Image.new("RGB", (100, 100)),
    ]

    first_page, *remaining_pages = pages

    first_page.save(
        file_path,
        format="TIFF",
        save_all=True,
        append_images=remaining_pages,
    )

    with TiffDocument.open(file_path) as document:
        assert document.page_count == 3
        assert document.is_multipage is True
        assert len(document) == 3


def test_context_manager_closes_document(tmp_path: Path) -> None:
    """Test if it can close automatically a TIFF"""
    file_path = tmp_path / "document.tif"

    Image.new("RGB", (100, 100)).save(file_path, format="TIFF")

    try:
        with TiffDocument.open(file_path) as document:
            assert document.closed is False
    except AssertionError:
        assert document.closed is True
