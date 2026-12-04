from sortedcontainers import SortedDict


def main():
    N = int(input())
    A = list(map(int, input().split()))
    d1 = {}
    for ai in A:
        d1[ai] = d1.get(ai, 0) + 1
    d2 = SortedDict()
    for k, v in d1.items():
        d2[v] = k
    max_k, max_v = d2.popitem()
    print(max_v, max_k)


if __name__ == "__main__":
    main()
