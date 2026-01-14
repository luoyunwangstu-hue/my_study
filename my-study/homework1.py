def make_map(n):
    rows = []
    for i in range(n):
        row = []
        for j in range(n):
            row.append(0)
        rows.append(row)
    return rows


def fill_snake(m):
    num = 1
    n = len(m)

    for i in range(n):
        if i % 2 == 0:
            for j in range(n):
                m[i][j] = num
                num = num + 1
        else:
            for j in range(n - 1, -1, -1):
                m[i][j] = num
                num = num + 1


def print_map(m):
    n = len(m)
    for i in range(n):
        for j in range(n):
            print(f"{m[i][j]:>2} ", end="")
        print("")


m = make_map(4)
fill_snake(m)
print_map(m)
