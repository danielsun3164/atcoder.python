import functools


def cmp(x, y):
    if x[1] < y[1]:
        return -1
    elif x[1] == y[1]:
        return 0
    else:
        return 1


def main():
    N = int(input())
    list = []
    for _ in range(N):
        list.append(tuple(map(int, input().split())))
    list.sort(key=functools.cmp_to_key(cmp))
    for a, b in list:
        print(a, b)


if __name__ == "__main__":
    main()
