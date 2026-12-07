from collections import defaultdict


def count_instructions(instructions):
    instructions_by_letter = defaultdict(int)
    for instruction in instructions.strip():
        instructions_by_letter[instruction] += 1
    return instructions_by_letter


def run():
    pattern = "roygbv"
    distances = defaultdict(dict)
    for start_index, start_letter in enumerate(pattern):
        for target_index, target_letter in enumerate(pattern):
            if start_index == target_index:
                distances[start_letter][target_letter] = len(pattern)
            else:
                diff_index = target_index - start_index
                if diff_index > 0:
                  distances[start_letter][target_letter] = diff_index
                else:
                  distances[start_letter][target_letter] = len(pattern) + diff_index
    print(distances)
    total_distance = 0
    current_position = "r"
    navigation_order = "rvbgyo"
    instruction_jump = len(pattern) - 1
    with open("input.txt") as infile:
        for instructions in infile:
            instructions_by_letter = count_instructions(instructions)
            for index, instruction in enumerate(navigation_order):
                instruction_count = instructions_by_letter[instruction]
                if instruction_count == 0:
                    instruction_jump -= 1
                    next
                else:
                    if index == 0:
                        total_distance = instruction_count * len(pattern)
                    else:
                        total_distance += instruction_jump + (instruction_count - 1) * len(pattern)
                    instruction_jump = len(pattern) - 1
            break
    print(total_distance)
        


if __name__ == "__main__":
    run()
    
