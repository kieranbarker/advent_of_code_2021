from pathlib import Path

path = Path(__file__).parent / "input.txt"
contents = path.read_text()
lines = contents.splitlines()
diagnostic_report = list(map(list, lines))
columns = list(zip(*diagnostic_report))
gamma_rate, epsilon_rate = "", ""

for col in columns:
    zeros, ones = 0, 0

    for bit in col:
        if bit == "0":
            zeros += 1
        elif bit == "1":
            ones += 1

    if zeros > ones:
        most_common_bit = "0"
        least_common_bit = "1"
    elif ones > zeros:
        most_common_bit = "1"
        least_common_bit = "0"

    gamma_rate += most_common_bit
    epsilon_rate += least_common_bit

gamma_rate = int(gamma_rate, 2)
epsilon_rate = int(epsilon_rate, 2)
power_consumption = gamma_rate * epsilon_rate
print(power_consumption)
