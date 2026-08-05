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
from pytiffkit.metadata import TiffMetadata, TiffTag
from pytiffkit.page import TiffPage

from ._version import __version__

__all__ = [
    "CloseDocumentError",
    "InvalidTiffError",
    "TiffDocument",
    "TiffError",
    "TiffFileNotFoundError",
    "TiffMetadata",
    "TiffPage",
    "TiffPageIndexError",
    "TiffTag",
    "UnsupportedFormatError",
    "__version__",
]
