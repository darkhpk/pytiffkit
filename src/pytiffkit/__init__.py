"""
# Copyright 2026 Darkhpk. All rights reserverd.
"""

from __future__ import annotations

from pytiffkit.document import TiffDocument
from pytiffkit.exceptions import (
    CloseDocumentError,
    InvalidTiffError,
    TiffError,
    TiffFileNotFoundError,
    TiffPageIndexError,
    UnsupportedFormatError,
)
from pytiffkit.page import TiffPage

from ._version import __version__

__all__ = [
    "CloseDocumentError",
    "InvalidTiffError",
    "TiffDocument",
    "TiffError",
    "TiffFileNotFoundError",
    "TiffPage",
    "TiffPageIndexError",
    "UnsupportedFormatError",
    "__version__",
]
