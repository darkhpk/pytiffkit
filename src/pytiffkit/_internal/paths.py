from pathlib import Path

from pytiffkit.exceptions import TiffOutputExistsError
from pytiffkit.types import PathInput


def prepare_output_path(
    path: PathInput,
    *,
    overwrite: bool,
) -> Path:
    """Validate and prepare an output path"""
    output_path = Path(path).expanduser()

    if output_path.exists():
        if output_path.is_dir():
            raise IsADirectoryError(
                f"Expected an output file, but received a directory: "
                f"{output_path}"
            )

        if not overwrite:
            raise TiffOutputExistsError(
                f"Output file already exists: {output_path}"
            )

    parent = output_path.parent

    if not parent.exists():
        parent.mkdir(parents=True)

    return output_path