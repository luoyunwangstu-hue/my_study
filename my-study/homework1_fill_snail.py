from util import maputil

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


def fill_snail_ex(m):
    n = len(m)
    directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]  # 右、下、左、上
    x, y, dir_idx = 0, 0, 0 # x 坐标, y 坐标, 方向索引
    dx, dy = directions[0] # 初始方向向右
    for num in range(1, n * n + 1):
        m[y][x] = num
        new_x, new_y = x + dx, y + dy # 计算新位置
        in_bound = 0 <= new_x < n and 0 <= new_y < n # 检查是否在边界内
        if in_bound and m[new_y][new_x] == 0: # 如果新位置在边界内而且没有被填充，则使用新位置
            x, y = new_x, new_y
            continue
        dir_idx = (dir_idx + 1) % 4  # 否则就更改方向
        dx, dy = directions[dir_idx] # 更新方向
        x, y = x + dx, y + dy        # 并移动到新位置


m = maputil.make_map(4)
fill_snail(m)
maputil.print_map(m)

m = maputil.make_map(4)
fill_snail_ex(m)
maputil.print_map(m)
