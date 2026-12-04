def main():
    N = int(input())
    i = 0
    while i < N:
        A, B = map(int, input().split())
        print(A + B)
        i += 1


if __name__ == "__main__":
    main()
