from pathlib import Path

from PIL import Image, TiffImagePlugin

from pytiffkit import TiffDocument


def test_save_page_as_singlepage_tiff(
    tmp_path: Path,
) -> None:
    source_path = tmp_path / "source.tif"
    output_path = tmp_path / "extracted.tif"

    pages = [
        Image.new("RGB", (100, 100)),
        Image.new("RGB", (200, 300)),
    ]

    pages[0].save(
        source_path,
        format="TIFF",
        save_all=True,
        append_images=pages[1:],
    )

    with TiffDocument.open(source_path) as document:
        result = document.pages[1].save(output_path)

    assert result == output_path
    assert output_path.exists()

    with TiffDocument.open(output_path) as extracted:
        assert extracted.page_count == 1
        assert extracted.pages[0].size == (200, 300)

def test_document_extract_page(tmp_path: Path) -> None:
    source_path = tmp_path / "source.tif"
    output_path = tmp_path / "page.tif"

    Image.new("RGB", (640, 480)).save(
        source_path,
        formate="TIFF",
    )

    with TiffDocument.open(source_path) as document:
        document.extract_page(0, output_path)

    assert output_path.exists()

def test_extracted_page_preserves_software_tag(tmp_path: Path) -> None:
    source_path = tmp_path / "source.tif"
    output_path = tmp_path / "output.tif"

    tiffinfo = TiffImagePlugin.ImageFileDirectory_v2()
    tiffinfo[305] = "PyTiffKit Test"

    Image.new("RGB", (320, 240)).save(
        source_path,
        format="TIFF",
        tiffinfo=tiffinfo,
    )

    with TiffDocument.open(source_path) as document:
        document.pages[0].save(output_path)

    with TiffDocument.open(output_path) as extracted:
        assert extracted.pages[0].metadata.software == "PyTiffKit Test"

def test_page_save_can_overwrite(tmp_path: Path) -> None:
    source_path = tmp_path / "source.tif"
    output_path = tmp_path / "output.tif"

    Image.new("RGB", (200, 300)).save(
        source_path,
        format="TIFF",
    )

    output_path.write_bytes(b"old content")

    with TiffDocument.open(source_path) as document:
        document.pages[0].save(
            output_path,
            overwrite=True,
        )

    with TiffDocument.open(output_path) as extracted:
        assert extracted.pages[0].size == (200, 300)

def test_pages_save_creates_parent_directory(tmp_path: Path) -> None:
    source_path = tmp_path / "source.tif"
    output_path = tmp_path / "pages" / "nested" / "page.tif"

    Image.new("RGB", (200, 300)).save(
        source_path,
        format="TIFF",
    )

    with TiffDocument.open(source_path) as document:
        document.pages[0].save(output_path)

    assert output_path.exists()