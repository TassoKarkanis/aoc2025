from .utils import *

Data1 = """L68
L30
R48
L5
R60
L55
L1
L99
R14
L82"""

def get_data():
    # load the data
    # data = Data1.splitlines()

    with open(get_data_file("p01-data.txt")) as fp:
        data = fp.read().splitlines()

    return data

def p01_part1():
    data = get_data()

    dial = 50
    count = 0
    for move in data:
        # make the move
        d = move[0]
        x = int(move[1:])
        if d == "R":
            dial += x
            dial = dial % 100
        else:
            dial -= x
            while dial < 0:
                dial += 100

        # check for zero
        if dial == 0:
            count += 1

    return count

def p01_part2():
    data = get_data()

    dial = 50
    count = 0

    # a helper function to flip the coordinate system
    def flip(d):
        nonlocal dial
        if d == "L":
            dial = (100 - dial) % 100
        
    for move in data:
        # get the move
        d = move[0]
        x = int(move[1:])

        # ignore moves of zero length
        if x == 0:
            continue

        # switch coordinate system for left moves
        flip(d)

        # account for the number of full rotations
        count += x // 100

        # increment the dial for the remainder
        dial += x % 100

        # check if we have rolled over
        if dial >= 100:
            count += 1
            dial = dial % 100
        
        # switch coordinate system back, if necessary
        flip(d)
        
    return count

__all__ = ["p01_part1", "p01_part2"]
