# TiffPages

## Object initializing
    from pytiffkit import TiffDocument

    with TiffDocument.open("scan.tif") as document:
        first_page = document.pages[0]

        print(first_page.index)
        print(first_page.width)
        print(first_page.height)
        print(first_page.mode)

## Inspect pages
    from tiffcraft import TiffDocument


    with TiffDocument.open("document.tif") as document:
        print(f"Document contains {document.page_count} pages.")

        for page in document.pages:
            print(
                f"Page {page.number}: "
                f"{page.width}x{page.height}, "
                f"mode={page.mode}"
            )

## Metadata
    from tiffcraft import TiffDocument


    with TiffDocument.open("document.tif") as document:
        print(f"Pages: {document.page_count}")

        for page in document.pages:
            print(
                f"Page {page.number}: "
                f"{page.width}x{page.height}"
            )

            print(
                f"Software: "
                f"{page.metadata.software}"
            )

            for tag in page.metadata:
                print(
                    tag.id,
                    tag.name,
                    tag.value,
                )