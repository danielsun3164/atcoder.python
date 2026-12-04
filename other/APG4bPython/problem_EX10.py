def main():
    N = int(input())
    # ここにプログラムを追記
    A = list(map(int, input().split()))
    avg = sum(A) // len(A)
    for i in range(0, N):
        print(abs(avg - A[i]))


if __name__ == "__main__":
    main()
