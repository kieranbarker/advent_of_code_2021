from pathlib import Path

path = Path(__file__).parent / "input.txt"
contents = path.read_text()
lines = contents.splitlines()

horizontal_position, depth = 0, 0

for line in lines:
    direction, unit = line.split(" ")
    unit = int(unit)

    match direction:
        case "forward":
            horizontal_position += unit
        case "down":
            depth += unit
        case "up":
            depth -= unit

print(horizontal_position * depth)
