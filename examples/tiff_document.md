# TiffDocument
## Object initialize
    from pytiffkit import TiffDocument
    
    with TiffDocument.open("invoice.tif") as document:
        print(f"File: {document.path.name}")
        print(f"Pages: {document.page_count}")
        print(f"Multipage: {document.is_multipage}")
        print(f"Format: {document.format}")