from util import maputil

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


m = maputil.make_map(4)
fill_snake(m)
maputil.print_map(m)
