from _continuation import continulet  # type: ignore[reportMissingImports]

M = 200


def invoke(_, func, arg):
    return func(arg)


def bootstrap(c):
    func, arg = c.switch()
    while True:
        to = continulet(invoke, func, arg)
        func, arg = c.switch(to=to)


c = continulet(bootstrap)
c.switch()


def f(n):
    if n <= 0:
        return 0

    next_n = n - 1 if (n.bit_count() & 1) else n - 2

    if n % M == 0:
        result = c.switch((f, next_n))
    else:
        result = f(next_n)

    return result + 1


def main():
    N = int(input())
    print(f(N))


if __name__ == "__main__":
    main()
