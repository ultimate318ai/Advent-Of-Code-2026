import pathlib


def read_from_file(file_path: pathlib.Path) -> list[str]:
    with file_path.open("r") as file:
        return [line.replace("\n", "") for line in file.readlines()]
