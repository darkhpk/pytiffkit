from tiffcraft import TiffDocument

# Save from page
with TiffDocument.open("multipage.tif") as document:
    page = document.pages[2]

    saved_path = page.save(
        "output/page-3.tif",
        overwrite=True,
    )

    print(
        f"Saved page {page.number} to {saved_path}"
    )

# Extract from document
with TiffDocument.open("document.tif") as document:
    document.extract_page(
        index=0,
        destination="first-page.tif",
    )