def main():
    N = int(input())
    A = int(input())
    # ここにプログラムを追記
    for i in range(1, N + 1):
        op, B = input().split()
        B = int(B)
        if op == "+":
            A += B
        if op == "-":
            A -= B
        if op == "*":
            A *= B
        if op == "/":
            if B == 0:
                print("error")
                break
            else:
                A //= B
        print(i, A)


if __name__ == "__main__":
    main()
