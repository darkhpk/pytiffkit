class TiffError(Exception):
    """TIFF generic exception"""


class TiffFileNotFoundError(TiffError, FileNotFoundError):
    """Error when tiff file is not found"""


class InvalidTiffError(TiffError):
    """Error when the tiff is invalid or corrupted"""


class UnsupportedFormatError(TiffError):
    """Error when the format is unsupported"""


class CloseDocumentError(TiffError):
    """Error when the document already closed"""


class TiffPageIndexError(TiffError, IndexError):
    """Error when TIFF page index is out of the valid range"""

class TiffOutputExistsError(TiffError, FileExistsError):
    """Error when an output file exists and overwrite is disabled"""