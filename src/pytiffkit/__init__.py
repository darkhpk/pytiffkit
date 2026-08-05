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
    TiffOutputExistsError,
    TiffPageIndexError,
    UnsupportedFormatError,
)
from pytiffkit.metadata import TiffMetadata, TiffTag
from pytiffkit.page import TiffPage
from pytiffkit.SaveOptions import SaveOptions

from ._version import __version__

__all__ = [
    "CloseDocumentError",
    "InvalidTiffError",
    "TiffDocument",
    "TiffError",
    "TiffFileNotFoundError",
    "TiffMetadata",
    "TiffOutputExistsError",
    "TiffPage",
    "TiffPageIndexError",
    "TiffTag",
    "SaveOptions",
    "UnsupportedFormatError",
    "__version__",
]
