def main():
    N, K = map(int, input().split())
    S = list(input().split())
    print(" ".join([si for si in S if len(si) >= K]))


if __name__ == "__main__":
    main()
