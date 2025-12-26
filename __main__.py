import sys

from . import *

answers = { "p01_part1": 1182,
            "p01_part2": 6907,
           }

def run_func(name):
    f = eval(name)
    actual = f()
    expected = answers[name]
    if actual == expected:
        msg = f"{actual} OK"
    else:
        msg = f"{actual} != {expected}"
    print(f"{name}: {msg}")

def main():
    args = sys.argv[1:]
    if len(args) > 0:
        # run the specified functions
        for name in args:
            run_func(name)
    else:
        module = dir(sys.modules[__name__])
        # run all functions
        for i in range(25):
            p = i + 1
            name1 = f"p{p:02}_part1"
            name2 = f"p{p:02}_part2"
            if name1 in module:
                run_func(name1)
            if name2 in module:
                run_func(name2)
        
if __name__ == '__main__':
    main()
