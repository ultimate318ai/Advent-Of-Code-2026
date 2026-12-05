import pathlib


def read_from_file(file_path: str) -> list[str]:
    with pathlib.Path(file_path).open("r") as file:
        return file.readlines()
