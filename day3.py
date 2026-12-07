from collections import defaultdict


def draw_matrix(matrix, highlights=None):
    if highlights is None:
        highlights = defaultdict(lambda: defaultdict(str))
    for y_index, row in enumerate(matrix):
        to_print = ""
        for x_index, value in enumerate(row):
            if (alt_value := highlights[y_index][x_index]):
                to_print += alt_value
            else:
                to_print += value
        print(to_print)
    print("------------")


def run():
    matrix = []
    with open("input.txt") as infile:
        for index, row in enumerate(infile):
            matrix.append(row.strip())

    draw_matrix(matrix)
    box_count = 0
    for y_index, row in enumerate(matrix[:-1]):
        for x_index, value in enumerate(row[:-1]):
            highlights = defaultdict(lambda: defaultdict(str))
            highlights[y_index][x_index] = "o"
            #draw_matrix(matrix, highlights)
            if value != "#":
                #print("next x")
                continue
            # navigate down, from the left
            for inner_y_index, lower_row in enumerate(matrix[y_index + 1:]):
                for inner_x_index, inner_value in enumerate(lower_row[:x_index + 1]):
                    actual_inner_y_index = y_index + inner_y_index + 1                    
                    highlights[actual_inner_y_index][inner_x_index] = "i"
                    #draw_matrix(matrix, highlights)
                    if inner_value != "#":
                        #print("next inner y")
                        continue
                    diff_y = actual_inner_y_index - y_index
                    diff_x = x_index - inner_x_index
                    v1_y = y_index + diff_x
                    v1_x = x_index + diff_y
                    v2_y = actual_inner_y_index + diff_x
                    v2_x = inner_x_index + diff_y

                    if v1_y >= len(matrix) or v2_y >= len(matrix) or v1_x >= len(row) or v2_x >= len(row):
                        #print("off sides")
                        continue
                    v1_value = matrix[v1_y][v1_x]
                    v2_value = matrix[v2_y][v2_x]
                    if v1_value == "#" and v2_value == v1_value:
                        box_count += 1
                        highlights[y_index][x_index] = "X"
                        highlights[actual_inner_y_index][inner_x_index] = "X"
                        highlights[v1_y][v1_x] = "X"
                        highlights[v2_y][v2_x] = "X"
                        #draw_matrix(matrix, highlights)
    print(box_count)
                
                
def part1_squares(matrix):
    box_count = 0
    for y_index, row in enumerate(matrix[:-1]):
        print(row)
        for x_index, value in enumerate(row[:-1]):
            if value != "#":
                continue
            for inner_index, inner_value in enumerate(row[x_index + 1:]):
                if inner_value != "#":
                    continue
                right_index = x_index + inner_index + 1
                # bottom left
                # bottom right
                bottom_y_index = (right_index - x_index) + y_index
                if bottom_y_index >= len(matrix):
                    continue
                bottom_row = matrix[bottom_y_index]
                bl_value = bottom_row[x_index]
                br_value = bottom_row[right_index]
                if bl_value == br_value and bl_value == "#":
                    box_count += 1
    print(box_count)
    return box_count
        


if __name__ == "__main__":
    run()
    
