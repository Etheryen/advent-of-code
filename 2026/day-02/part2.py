def read_lines(filename):
    with open(filename) as file:
        return [line.rstrip() for line in file if line != "\n"]


def solve(lines):
    instructions = lines[0]
    longest_order = {color: i for i, color in enumerate("oygbvr")}
    instructions = "".join(sorted(instructions, key=lambda k: -longest_order[k]))

    order = {color: i for i, color in enumerate("roygbv")}

    color = "r"
    total = 0
    for instruction in instructions:
        distance = (order[instruction] - order[color]) % len(order)
        if color == instruction:
            distance = len(order)

        print(f"{color} to {instruction}: {distance}")

        color = instruction
        total += distance

    return total


lines = read_lines("input.txt")
print(solve(lines))
