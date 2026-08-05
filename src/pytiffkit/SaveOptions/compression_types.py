from __future__ import annotations

from enum import Enum


class Compression(Enum):
    """Represent  a TIFF compression options."""
    """NONE: none
    LZW: lzw
    DEFLATE: deflate
    PACKBITS: packbits
    JPEG: jpeg
    CCITT_GROUP4: ccitt_group4"""