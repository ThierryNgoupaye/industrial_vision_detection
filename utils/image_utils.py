from pathlib import Path


IMAGE_EXTENSIONS = {
    ".png",
    ".jpg",
    ".jpeg",
    ".bmp",
    ".tif",
    ".tiff"
}


def is_image(file_path):
    """
    Check whether a file has a supported image extension.
    """

    file_path = Path(file_path)

    return (
        file_path.is_file()
        and file_path.suffix.lower() in IMAGE_EXTENSIONS
    )


def get_image_paths(directory):
    """
    Recursively retrieve all supported image files
    from a directory.
    """

    directory = Path(directory)

    return sorted(
        path
        for path in directory.rglob("*")
        if is_image(path)
    )


def count_images(directory):
    """
    Recursively count supported image files
    in a directory.
    """

    return len(get_image_paths(directory))