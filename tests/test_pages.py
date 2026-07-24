from pathlib import Path

from PIL import Image

from pytiffkit import TiffDocument


def test_page_properties(tmp_path: Path) -> None:
    file_path = tmp_path / "page.tif"

    Image.new("RGB", (640, 480)).save(file_path, format="TIFF")

    with TiffDocument.open(file_path) as document:
        page = document.pages[0]

        assert page.index == 0
        assert page.number == 1
        assert page.width == 640
        assert page.height == 480
        assert page.size == (640, 480)
        assert page.mode == "RGB"


def test_multipage_properties(tmp_path: Path) -> None:
    file_path = tmp_path / "multipage.tif"

    first_page = Image.new("RGB", (100, 200))
    second_page = Image.new("RGB", (300, 400))

    first_page.save(
        file_path,
        format="TIFF",
        save_all=True,
        append_images=[second_page],
    )

    with TiffDocument.open(file_path) as document:
        assert document.pages[0].size == (100, 200)
        assert document.pages[1].size == (300, 400)


def test_pages_support_negative_index(tmp_path: Path) -> None:
    file_path = tmp_path / "negative_index.tif"

    pages = [
        Image.new("RGB", (100, 100)),
        Image.new("RGB", (200, 200)),
        Image.new("RGB", (300, 300)),
    ]

    pages[0].save(file_path, format="TIFF", save_all=True, append_images=pages[1:])

    with TiffDocument.open(file_path) as document:
        assert document.pages[-1].index == 2
        assert document.pages[-1].size == (300, 300)


def test_pages_support_slicing(tmp_path: Path) -> None:
    file_path = tmp_path / "multipage.tif"

    pages = [
        Image.new("RGB", (100, 100)),
        Image.new("RGB", (200, 200)),
        Image.new("RGB", (300, 300)),
        Image.new("RGB", (400, 400)),
    ]

    pages[0].save(file_path, format="TIFF", save_all=True, append_images=pages[1:])

    with TiffDocument.open(file_path) as document:
        selected_pages = document.pages[1:3]

        assert len(selected_pages) == 2
        assert selected_pages[0].index == 1
        assert selected_pages[1].index == 2
