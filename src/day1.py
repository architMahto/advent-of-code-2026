from src.utils import utils
from math import prod

def count_ids():
    data = utils.parse_input("src/inputs/day1.txt")
    ids = dict()

    for row in data:
        if row in ids:
            ids[row] += 1
        else:
            ids[row] = 1

    return ids

def part1():
    ids = count_ids()

    most_common_ids = [int(x[0]) for x in sorted(ids.items(), key=lambda x: x[1], reverse=True)[:3]]
    print(most_common_ids)
    print(prod(most_common_ids))

def part2():
    ids = count_ids()

    least_common_ids = [int(x[0]) for x in sorted(ids.items(), key=lambda x: x[1])[:3]]
    print(least_common_ids)
    print(prod(least_common_ids))