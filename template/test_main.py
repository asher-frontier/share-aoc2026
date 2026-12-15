from pathlib import Path
from d1.main import run

TEST_FILE_NAME = Path(__file__).parent / "example.txt"

def test_part1():
    p1,_ = run(TEST_FILE_NAME)
    assert (p1) == 186276