from pathlib import Path

from PIL import Image

from pytiffkit import TiffDocument


def test_page_image(tmp_path: Path) -> None:
    file_path = tmp_path / "document.tif"
    
    Image.new("RGB", (640, 480)).save(file_path, format="TIFF")

    with TiffDocument.open(file_path) as document:
        page = document.pages[0]
        image = page.image
        assert image.width == 640
        assert image.height == 480