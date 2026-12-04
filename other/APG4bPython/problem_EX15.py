def main():
    N, S = map(int, input().split())

    A = list(map(int, input().split()))
    P = list(map(int, input().split()))

    # リンゴ・パイナップルをそれぞれ1つずつ購入するとき合計S円になるような買い方が何通りあるか
    # ここにプログラムを追記
    mp = {}
    for pi in P:
        mp[pi] = mp.get(pi, 0) + 1
    answer = 0
    for ai in A:
        answer += mp.get(S - ai, 0)
    print(answer)


if __name__ == "__main__":
    main()
