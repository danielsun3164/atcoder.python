def main():
    N, M = map(int, input().split())
    AB = [list(map(int, input().split())) for i in range(M)]
    # ここにコードを追記する
    d = [["-" for _ in range(N)] for _ in range(N)]
    for abi in AB:
        d[abi[0] - 1][abi[1] - 1] = "o"
        d[abi[1] - 1][abi[0] - 1] = "x"
    for di in d:
        print(" ".join(di))


if __name__ == "__main__":
    main()
