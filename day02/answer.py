
steps = list()
with open("input.txt") as f:
    for line in f:
        steps = list(line.strip())
        
roygbv = dict(zip(list('roygbv'), range(0, 7)))
def part_one():
    ans = 0
    pos = 'r'
    for step in steps:
        distance = roygbv[step] - roygbv[pos]
        if distance <= 0:
            distance += 6
        pos = step
        ans += distance
    print(ans)

def part_two():
    ans = 0
    step_to_count = dict()
    for step in steps:
        step_to_count[step] = step_to_count.get(step, 0) + 1
    counts = step_to_count.values()
    ans += sum([x-1 for x in counts if x > 1]) * 6
    # best order... roygbv reversed ... rvbgyo.. gasp!
    rvbgyo = dict(zip(list('rvbgyo'), range(0, 7)))

    distinct_steps = [(k,v) for k,v in roygbv.items() if k in steps]
    not_interval_steps = sorted(distinct_steps, key=lambda x:rvbgyo[x[0]])
    current_step = 0 # r
    for step in [x for _, x in not_interval_steps]:
        distance = step - current_step
        if distance <= 0:
            distance += 6
        current_step = step
        ans += distance
    print(ans)

part_two()