class RndSeq:
    def __init__(self, x0, n):
        self.x = x0
        self.n = n
        self.count = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.n >= 0 and self.count >= self.n:
            raise StopIteration

        self.x = (22695477 * self.x + 1) % (2 ** 32)
        self.count += 1
        return self.x


def rnd_gen(x0, n):
    x = x0
    count = 0

    while n < 0 or count < n:
        x = (22695477 * x + 1) % (2 ** 32)
        yield x
        count += 1


def main():
    print(list(RndSeq(2, 10)))
    print(list(rnd_gen(2, 10)))


if __name__ == "__main__":
    main()
