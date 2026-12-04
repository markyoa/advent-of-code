#!/usr/bin/env python3

from utils import read_input

data = read_input()

# slot (i mod p) of o, v, y
# min pattern length where 2 fixed colors dont fall into a same bracket spot

# tuple (c, slot) .. set
# min p len (set)

# for pi in plen
# slot ( i mod p )
# i all p slots differnet we have a oattern 

# Dont have to construct just need the pLen
# def construct_pattern(calculatedSlot, pLen):
#     if calculatedSlot is None:
#         return 1


def get_fixed_line_slots(line):
    return {(c, pos) for pos, c in enumerate(line) if c != '?'}

def get_fixed_data_slots(data):
    data = "".join(data.split())
    return {(c, pos) for pos, c in enumerate(data) if c != '?'}

def calculate_slots(fixedSlots, maxLen):
    if not fixedSlots:
        return None, 1

    minLen = len({c for c, _ in fixedSlots})
    for pLen in range(minLen, maxLen + 1):
        slots = {}
        for c, pos in fixedSlots:
            if slots.setdefault(pos % pLen, c) != c:
                break
        else:
            return slots, pLen

    return None, 1

def part1(data):
    return sum(
        calculate_slots(get_fixed_line_slots(line), len(line))[1]
        for line in data.splitlines()
    )

def part2(data):
    flat = "".join(data.split())
    return calculate_slots(get_fixed_data_slots(flat), len(flat))[1]

print("Total line instructions:", part1(data))
print("Total instructions:", part2(data))
