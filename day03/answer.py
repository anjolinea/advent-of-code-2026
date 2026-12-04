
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
    pass

part_one()