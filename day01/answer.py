
ids = list()
with open("input.txt") as f:
    for line in f:
        ids.append(int(line))
        

def part_one():
    # doing this PURE
    id_to_count = dict()
    for id in ids:
        id_to_count[id] = id_to_count.get(id, 0) + 1
    count_to_id = [(count, id) for id, count in id_to_count.items()]
    count_to_id.sort(reverse=True)
    ans = count_to_id[0][1] * count_to_id[1][1] * count_to_id[2][1]

    print(ans)

def part_two():
    # same shit lol
    id_to_count = dict()
    for id in ids:
        id_to_count[id] = id_to_count.get(id, 0) + 1
    count_to_id = [(count, id) for id, count in id_to_count.items()]
    count_to_id.sort(reverse=False)
    ans = count_to_id[0][1] * count_to_id[1][1] * count_to_id[2][1]

    print(ans)

part_two()