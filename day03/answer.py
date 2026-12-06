
grid = list()
with open("input.txt") as f:
    for line in f:
        grid.append(list(line.strip()))
        
def part_one():
    ans = 0
    for y_0, row in enumerate(grid):
        for x_0 in [a[0] for a in list(enumerate(row)) if a[1] == "#"]:
            for x_1 in [a[0] for a in list(enumerate(row)) if a[0] > x_0 and a[1] == "#"]:
                length = x_1 - x_0
                if y_0+length < len(grid) and grid[y_0+length][x_0] == "#" and grid[y_0+length][x_1] == "#":
                    ans += 1
    print(ans)

def part_two():
    ans = 0
    for y_0, row in enumerate(grid):
        for x_0 in [a[0] for a in list(enumerate(row)) if a[1] == "#"]:
            for y_r in range(0, y_0+1):
                for x_1 in [a[0] for a in list(enumerate(grid[y_r])) if a[0] > x_0 and a[1] == "#"]:
                    length_vert = y_r - y_0 # -2
                    length_hor = x_1 - x_0  # +4

                    # BASH!!!
                    if y_0+length_hor < len(grid) and 0 <= x_0-length_vert < len(row)\
                        and grid[y_0+length_hor][x_0-length_vert] == "#" and\
                        y_r+length_hor < len(grid) and 0 <= x_1-length_vert < len(row)\
                        and grid[y_r+length_hor][x_1-length_vert] == "#":
                        
                        ans += 1
    print(ans)

part_two()