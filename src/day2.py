from collections import Counter

COLORS = 'roygbv'

def get_data():
    with open("src/inputs/day2.txt") as f:
        return f.read().strip()

def part1():
    pos, distance = 0, 0
    for ch in get_data():
        target = COLORS.index(ch)
        step = (target - pos) % len(COLORS) or len(COLORS)
        distance += step
        pos = target

    return distance

def part2():
    instructions = Counter(get_data())
    instruction = COLORS[0]
    total = 0

    while instructions.total() > 0:
        distances = [((i - COLORS.index(instruction)) % len(COLORS) or len(COLORS), ch) for i, ch in enumerate(COLORS) if instructions[ch] > 0]
        furthest_distance, instruction = max(distances)
        total += furthest_distance
        instructions[instruction] -= 1

    return total

