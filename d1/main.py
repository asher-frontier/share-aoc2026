from pathlib import Path

# FILE_NAME = Path(__file__).parent / "input.txt"
FILE_NAME = Path(__file__).parent / "example.txt"

def load(file_name):
    with open(file_name, "r", encoding="utf-8") as file:
        lines = file.read().splitlines()
    return lines

def run(file_name):
    ans_p1 = 0
    data = load(file_name)
    # print(data)

    return ans_p1

if __name__ == '__main__':
    p1 = run(FILE_NAME)
    print(p1)
