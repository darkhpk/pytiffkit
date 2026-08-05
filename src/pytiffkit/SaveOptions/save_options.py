from typing import TypedDict

from PIL import Image

class SaveOptions(TypedDict, total=False):
    format: str
    save_all: bool
    append_images: list[Image.Image]
    compression: str
    tiffinfo: object
    