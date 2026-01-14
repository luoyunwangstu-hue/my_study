def make_map(n):
    rows = []
    for i in range(n):
        row = []
        for j in range(n):
            row.append(0)
        rows.append(row)
    return rows


def fill_snail(m):
    n = len(m)
    num = 1

    top = 0
    bottom = n - 1
    left = 0
    right = n - 1

    while num <= n * n:

        # 从左到右（最上面一行）
        for j in range(left, right + 1):
            m[top][j] = num
            num = num + 1
        top = top + 1

        for i in range(top, bottom + 1):
            m[i][right] = num
            num = num + 1
        right = right - 1

        for j in range(right, left - 1, -1):
            m[bottom][j] = num
            num = num + 1
        bottom = bottom - 1

        for i in range(bottom, top - 1, -1):
            m[i][left] = num
            num = num + 1
        left = left + 1


def print_map(m):
    n = len(m)
    for i in range(n):
        for j in range(n):
            print(f"{m[i][j]:>2} ", end="")
        print("")


m = make_map(4)
fill_snail(m)
print_map(m)
