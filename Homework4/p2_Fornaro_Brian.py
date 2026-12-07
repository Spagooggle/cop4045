# -*- coding: utf-8 -*-
from functools import reduce
from itertools import filterfalse, islice

from p1_Fornaro_Brian import rnd_gen


def gen_rndtup(m):
    numbers = rnd_gen(1, -1)

    while True:
        a = next(numbers) % m
        b = next(numbers) % m
        yield min(a, b), max(a, b)


def main():
    print("a)")
    print(list(islice(gen_rndtup(10), 8)))

    print("b)")
    pairs = filterfalse(lambda t: t[0] + t[1] < 6, gen_rndtup(10))
    print(list(islice(pairs, 8)))

    print("c)")
    first = (x % 101 for x in rnd_gen(1, -1))
    second = (x % 101 for x in rnd_gen(2, -1))
    pairs = ((a, b) for a, b in zip(first, second) if a <= b)
    for pair in islice(pairs, 8):
        print(pair)

    print("d)")
    numbers = map(lambda x: x % 101, rnd_gen(1, -1))
    numbers = filter(lambda x: x % 13 == 0, numbers)
    print(list(islice(numbers, 10)))

    print("e)")
    pairs = gen_rndtup(m=10)
    totals = map(lambda t: (t, t[0] + t[1]), pairs)
    totals = filter(lambda t: t[1] >= 5, totals)
    pairs = map(lambda t: t[0], totals)
    result = reduce(lambda a, b: (a[0] + b[0], a[1] + b[1]),
                    islice(pairs, 10), (0, 0))
    print(result)


if __name__ == "__main__":
    main()
