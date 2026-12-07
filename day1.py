from collections import defaultdict
import math


def comp(k):
    return k[1]


def run():
    values = defaultdict(int)
    with open("input.txt") as infile:
        for value in infile:
            values[int(value)] += 1
    sorted_values = sorted(values.items(), key=comp, reverse=True)
    print(math.prod([v[0] for v in sorted_values[:3]]))
    sorted_values = sorted(values.items(), key=comp)
    print(math.prod([v[0] for v in sorted_values[:3]]))
        


if __name__ == "__main__":
    run()
    
