import os
from typing import List

DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")

def filepath(filename: str) -> str:
    return os.path.join(DATA_DIR, filename)

def ensure_data_dir():
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)

def read_lines(filename: str) -> List[str]:
    ensure_data_dir()
    path = filepath(filename)
    if not os.path.exists(path):
        open(path, "w", encoding="utf-8").close()
        return []
    with open(path, "r", encoding="utf-8") as f:
        lines = [line.strip() for line in f.readlines() if line.strip()]
    return lines

def write_lines(filename: str, lines: List[str]) -> None:
    ensure_data_dir()
    path = filepath(filename)
    with open(path, "w", encoding="utf-8") as f:
        for line in lines:
            f.write(line.rstrip("\n") + "\n")

def append_line(filename: str, line: str) -> None:
    ensure_data_dir()
    path = filepath(filename)
    with open(path, "a", encoding="utf-8") as f:
        f.write(line.rstrip("\n") + "\n")
