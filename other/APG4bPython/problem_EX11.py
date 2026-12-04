def main():
    S = input()
    # ここにプログラムを追記
    a = int(S[0])
    for i in range(1, len(S), 2):
        op = S[i]
        b = int(S[i + 1])
        if op == "+":
            a += b
        else:
            a -= b
    print(a)


if __name__ == "__main__":
    main()
