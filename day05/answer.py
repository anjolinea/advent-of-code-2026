from itertools import product

BUTTONS = list()
with open("input.txt") as f:
    for line in f:
        BUTTONS = line.split(" ")

def apply_button(button, orig_value):
    button = button[1:-1]
    if button.isdigit():
        return int(str(orig_value) + button)
    elif button.startswith("*"):
        return orig_value * int(button[1:])
    elif button.startswith("/"):
        return orig_value // int(button[1:])
    elif "->" in button:
        old, new = button.split("->")
        return int(str(orig_value).replace(old, new))
    elif button == "oct":
        oct_num_str = oct(orig_value)[2:]
        return int(oct_num_str)
    elif button == "bksp":
        if len(str(orig_value)) > 1:
            return int(str(orig_value)[:-1])
        return 0
    else:
        raise ValueError(f"button is {button}")


def apply_buttons(buttons):
    val = 0
    for button in buttons:
        val = apply_button(button, val)
    return val
    

def part_one():
    distinct_vals = set()
    for i in range(4):
        buttons_list = list(product(BUTTONS, repeat=i))
        for buttons_to_try in buttons_list:
            num = apply_buttons(buttons_to_try)
            distinct_vals.add(num)
    print(sum(distinct_vals))


def part_two():
    old_vals = set([0])
    all_vals = set([0])
    while True:
        new_vals = set()
        for input in old_vals:
            for button in BUTTONS:
                output = apply_button(button, input)
                if output not in all_vals and output < 10000:
                    all_vals.add(output)
                    new_vals.add(output)
        print(all_vals)
        if len(new_vals) == 0:
            break
        old_vals = new_vals
    print(sum(all_vals))

part_two()
