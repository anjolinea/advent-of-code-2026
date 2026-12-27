orig_adjacencies = dict()
with open("input.txt") as f:
    for line in f:
        line = line.strip()
        end, ends = line.split("-")
        ends = ends.split(",")

        orig_adjacencies[int(end)] = orig_adjacencies.get(int(end), set())
        orig_adjacencies[int(end)].update(set([int(x) for x in ends]))
        
        for oend in ends:
            orig_adjacencies[int(oend)] = orig_adjacencies.get(int(oend), set())
            orig_adjacencies[int(oend)].add(int(end))

import copy
def remove_edges(adjs):
    new_adjs = copy.deepcopy(adjs)
    for node, nodes in adjs.items():
        if len(nodes) < 4:
            # remove node
            for onode in nodes:
                if onode in new_adjs and node in new_adjs[onode]:
                    new_adjs[onode].remove(node)
            new_adjs.pop(node)
    return new_adjs


# move from old -> new to corner
def move_to_corner(old, new, adjs, num_steps=1):
    new_adjs = adjs[new]
    for new_adj in new_adjs:
        if new_adj != old:
            if len(adjs[new_adj]) == 2:
                return new_adj, num_steps+1
            elif len(adjs[new_adj]) == 3:
                return move_to_corner(new, new_adj, adjs, num_steps+1)
            

def outer_corner_to_inner_corner(ocorner, adjs):
    first_adj = next(iter(adjs[ocorner]))
    for x in adjs[first_adj]:
        if len(adjs[x]) == 4:
            return x

            
def part_one():
    # corners of the n x n grid have 2 orig_adjacencies
    # edges of the n x n grid have 3 orig_adjacencies
    # after removing the corners and edges, we have a (n-1)x(n-1) square
    
    adjs = orig_adjacencies
    while len(adjs) >= 2:
        adjs = remove_edges(adjs)

    print(next(iter(adjs)))


def part_two():
    ONE_COORDS = (47,30)
    TWO_COORDS = (29,59)
    THREE_COORDS = (56,35)

    smaller_adjs = orig_adjacencies
    while len(smaller_adjs) >= 2:
        smaller_adjs = remove_edges(smaller_adjs)
        if min([len(smaller_adjs[1]), len(smaller_adjs[2]), len(smaller_adjs[3])]) <= 3:
            break

    # when at least one of them is an edge, get adjacencies and info
    print(smaller_adjs[1])
    print(smaller_adjs[2])
    print(smaller_adjs[3]) 
    # 1 and 3 are edges, 2 is a inner node 
    # the coords tell us that (56, 30) is a corner

    # see if 2026 is in the smaller grid or not - it is an inner node
    print(smaller_adjs[2026])

    # what is the corner for (56,30)? Ans: 584
    for x in {1666, 789, 701}:
        print(move_to_corner(1, x, smaller_adjs))
    for x in {1657, 1540, 1623}:
        print(move_to_corner(3, x, smaller_adjs))

    for x, y in smaller_adjs.items():
        if len(y) == 2:
            print(x, y)

    # a 32 x 32 grid
    n = 32
    m = n

    # when does 2026 go on the edge?
    smallest_adjs = smaller_adjs
    while len(smallest_adjs) >= 2:
        smallest_adjs = remove_edges(smallest_adjs)
        m -= 1
        if len(smallest_adjs[2026]) <= 3:
            break
    
    print(smallest_adjs[2026])
    print(m)

    # m=25. what corner does 2026 go to? 
    for x in smallest_adjs[2026]:
        print(move_to_corner(2026, x, smallest_adjs))

    # where are 206 and 1105 a corner at?
    first_corner = 584
    second_corner = 1405
    third_corner = 1316
    fourth_corner = 407
    more_adjs = smaller_adjs
    for _ in range(n-m):
        first_corner = outer_corner_to_inner_corner(first_corner, more_adjs)
        second_corner = outer_corner_to_inner_corner(second_corner, more_adjs)
        third_corner = outer_corner_to_inner_corner(third_corner, more_adjs)
        fourth_corner = outer_corner_to_inner_corner(fourth_corner, more_adjs)
        more_adjs = remove_edges(more_adjs)
    
    print(first_corner, second_corner, third_corner, fourth_corner)


part_two()