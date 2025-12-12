from pathlib import Path

path = Path(__file__).parent / "input.txt"
contents = path.read_text()
lines = contents.splitlines()

measurements = list(map(int, lines))
increases = 0

for i in range(1, len(measurements)):
    if measurements[i] > measurements[i - 1]:
        increases += 1

print(increases)
