from pathlib import Path

path = Path(__file__).parent / "input.txt"
contents = path.read_text()
lines = contents.splitlines()

measurements = list(map(int, lines))
increases = 0

for i in range(1, len(measurements)):
    current_window = measurements[i : i + 3]
    previous_window = measurements[i - 1 : i + 2]

    if sum(current_window) > sum(previous_window):
        increases += 1

print(increases)
