from pathlib import Path


def count_bits(col):
    zeros, ones = 0, 0

    for bit in col:
        if bit == "0":
            zeros += 1
        elif bit == "1":
            ones += 1

    return (zeros, ones)


def find_most_common_bit(zeros, ones):
    if zeros > ones:
        most_common_bit = "0"
    elif ones > zeros:
        most_common_bit = "1"
    else:
        most_common_bit = "1"

    return most_common_bit


def find_least_common_bit(zeros, ones):
    if zeros < ones:
        least_common_bit = "0"
    elif ones < zeros:
        least_common_bit = "1"
    else:
        least_common_bit = "0"

    return least_common_bit


def find_oxygen_generator_rating(lines):
    i = 0

    while len(lines) > 1 and i < len(lines[0]):
        col = [line[i] for line in lines]
        zeros, ones = count_bits(col)
        most_common_bit = find_most_common_bit(zeros, ones)
        lines = [line for line in lines if line[i] == most_common_bit]
        i += 1

    return int(lines[0], 2)


def find_co2_scrubber_rating(lines):
    i = 0

    while len(lines) > 1 and i < len(lines[0]):
        col = [line[i] for line in lines]
        zeros, ones = count_bits(col)
        least_common_bit = find_least_common_bit(zeros, ones)
        lines = [line for line in lines if line[i] == least_common_bit]
        i += 1

    return int(lines[0], 2)


path = Path(__file__).parent / "input.txt"
contents = path.read_text()
lines = contents.splitlines()

oxygen_generator_rating = find_oxygen_generator_rating(lines[:])
co2_scrubber_rating = find_co2_scrubber_rating(lines[:])
life_support_rating = oxygen_generator_rating * co2_scrubber_rating

print(life_support_rating)
