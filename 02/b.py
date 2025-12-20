from pathlib import Path

path = Path(__file__).parent / "input.txt"
contents = path.read_text()
lines = contents.splitlines()

horizontal_position, depth, aim = 0, 0, 0

for line in lines:
    direction, unit = line.split(" ")
    unit = int(unit)

    match direction:
        case "down":
            aim += unit
        case "up":
            aim -= unit
        case "forward":
            horizontal_position += unit
            depth += aim * unit

print(horizontal_position * depth)
