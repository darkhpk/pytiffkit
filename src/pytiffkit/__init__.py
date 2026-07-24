"""
# Copyright 2026 Darkhpk. All rights reserverd.
"""

from __future__ import annotations
from ._version import __version__

from pytiffkit.document import TiffDocument
from pytiffkit.exceptions import (
    CloseDocumentError,
    InvalidTiffError,
    TiffError,
    TiffFileNotFoundError,
    UnsupportedFormatError,
)

__all__ = [
    "CloseDocumentError",
    "InvalidTiffError",
    "TiffDocument",
    "TiffError",
    "TiffFileNotFoundError",
    "UnsupportedFormatError",
]
