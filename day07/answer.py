directions = dict()
point_coords_found = dict()
# {"A": ('at', 10606, 13707), "B": ('from', 'A', 17,-161), "SHOVEL": ('between', 'F', 'C')}
with open("input.txt") as f:
    for line in f:
        line = line.strip()
        point = ''
        direction = ()
        if " is at " in line:
            point, coords = tuple(line.split(" is at "))
            coords = [int(x) for x in coords.split(",")]
            direction = ('at', coords[0], coords[1])

        elif " is between " in line:
            point, betweens = tuple(line.split(" is between "))
            points_between = betweens.split(" and ")
            direction = ('between', points_between[0], points_between[1])
        elif " from " in line:
            point, place = tuple(line.split(" is "))
            rel_coords, from_point = place.split(" from ")
            rel_coords = [int(x) for x in rel_coords.split(",")]
            direction = ('from', from_point, rel_coords[0], rel_coords[1])
        
        directions[point] = direction


def from_coords(from_point, x_delta, y_delta):
    return (point_coords_found[from_point][0] + x_delta, 
            point_coords_found[from_point][1] + y_delta)


def between_coords(beg_point, end_point):
    return ((point_coords_found[beg_point][0] + point_coords_found[end_point][0]) // 2,
            (point_coords_found[beg_point][1] + point_coords_found[end_point][1]) // 2)


def part_one():
    points_needed = ['SHOVEL']
    new_points_added = points_needed
    
    # get necessary points
    while len(new_points_added) > 0:
        newer_points_added = []
        for x in new_points_added:
            direction = directions[x]
            if direction[0] == 'between':
                if direction[1] not in points_needed:
                    newer_points_added.append(direction[1])
                if direction[2] not in points_needed:
                    newer_points_added.append(direction[2])
            elif direction[0] == 'from':
                if direction[1] not in points_needed:
                    newer_points_added.append(direction[1])
            elif direction[0] == 'at':
                if x not in points_needed:
                    newer_points_added.append(x)
        points_needed.extend(newer_points_added)
        new_points_added = newer_points_added
    
    # go opposite way should guarantee we can fill out every point
    points_reversed = points_needed[::-1]
    for point in points_reversed:
        direction = directions[point]
        coords = None
        if direction[0] == 'between':
            coords = between_coords(direction[1], direction[2])
        elif direction[0] == 'from':
            coords = from_coords(direction[1], direction[2], direction[3])
        elif direction[0] == 'at':
            coords = (direction[1], direction[2])
        
        if coords is None:
            raise ValueError("uhoh")
        point_coords_found[point] = coords
    
    print(point_coords_found)

part_one()

