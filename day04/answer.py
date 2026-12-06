from itertools import product

barcodes = list()
with open("input.txt") as f:
    for line in f:
        barcodes.append(list(line.strip()))

def possible_barcode_with_length(b, l):
    # is b[:l] a possible repeating pattern for the rest?
    reps = [b[i:i+l] for i in range(0, len(b), l)]
    for i in range(l):
        chosen_letter = None
        for rep in reps:
            if i >= len(rep):
                continue
            if rep[i] != '?':
                if chosen_letter is None:
                    chosen_letter = rep[i]
                elif chosen_letter != rep[i]:
                    return False
    return True

def get_min_possible_barcode_length(b):
    for l in range(1, len(b)+1):
        if possible_barcode_with_length(b, l):
            return l

def part_one():
    ans = 0    
    for barcode in barcodes:
        barcode_ans = get_min_possible_barcode_length(barcode)
        ans += barcode_ans
    print(ans)

def part_two():
    big_barcode = []
    for barcode in barcodes:
        big_barcode.extend(barcode)
    ans = get_min_possible_barcode_length(big_barcode)
    print(ans)
        
part_two()