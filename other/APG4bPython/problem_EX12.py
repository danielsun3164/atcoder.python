def main():
    N = int(input())  # 生徒の数Nを読み込む
    T = list(map(int, input().split()))  # 各生徒のゴールまでの時間を読み込む
    # ここにプログラムを追記
    print(min(range(len(T)), key=T.__getitem__) + 1)


if __name__ == "__main__":
    main()
