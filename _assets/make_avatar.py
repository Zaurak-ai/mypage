"""把白色背景的圆形头像图裁成透明 PNG。

1. 按非白像素自动求包围盒
2. 从四边做泛洪填充，只把「与边缘连通的白色」变成透明（内部白色元素保留）
3. 对边缘残留的白边做一次羽化，去掉锯齿白圈
"""

from collections import deque

from PIL import Image

SRC = "avatar-src.jpg"
OUT = "avatar.png"
SIZE = 512
WHITE_THRESHOLD = 245

im = Image.open(SRC).convert("RGBA")
w, h = im.size
px = im.load()

# ---- 1. 求非白包围盒 ----
min_x, min_y, max_x, max_y = w, h, -1, -1
for y in range(h):
    for x in range(w):
        r, g, b, _ = px[x, y]
        if min(r, g, b) < WHITE_THRESHOLD:
            if x < min_x:
                min_x = x
            if x > max_x:
                max_x = x
            if y < min_y:
                min_y = y
            if y > max_y:
                max_y = y

print(f"bbox = ({min_x}, {min_y}) - ({max_x}, {max_y})  {max_x-min_x+1}x{max_y-min_y+1}")

im = im.crop((min_x, min_y, max_x + 1, max_y + 1))
w, h = im.size
px = im.load()

# ---- 2. 从边缘泛洪，白色 -> 全透明 ----
visited = [[False] * h for _ in range(w)]
queue = deque()
for x in range(w):
    for y in (0, h - 1):
        if not visited[x][y]:
            queue.append((x, y))
for y in range(h):
    for x in (0, w - 1):
        if not visited[x][y]:
            queue.append((x, y))

while queue:
    x, y = queue.popleft()
    if visited[x][y]:
        continue
    visited[x][y] = True
    r, g, b, a = px[x, y]
    if min(r, g, b) < WHITE_THRESHOLD:
        continue
    px[x, y] = (r, g, b, 0)
    for nx, ny in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)):
        if 0 <= nx < w and 0 <= ny < h and not visited[nx][ny]:
            queue.append((nx, ny))

# ---- 3. 羽化残留白边 ----
for y in range(h):
    for x in range(w):
        r, g, b, a = px[x, y]
        if a == 0 or min(r, g, b) < 200:
            continue
        near_transparent = False
        for dx in (-2, -1, 0, 1, 2):
            for dy in (-2, -1, 0, 1, 2):
                nx, ny = x + dx, y + dy
                if 0 <= nx < w and 0 <= ny < h and px[nx, ny][3] == 0:
                    near_transparent = True
                    break
            if near_transparent:
                break
        if near_transparent:
            whiteness = min(r, g, b) / 255
            px[x, y] = (r, g, b, int(255 * (1 - whiteness)))

# ---- 4. 补成正方形并缩放 ----
side = int(max(w, h) * 1.06)
canvas = Image.new("RGBA", (side, side), (0, 0, 0, 0))
canvas.paste(im, ((side - w) // 2, (side - h) // 2))
canvas = canvas.resize((SIZE, SIZE), Image.LANCZOS)
canvas.save(OUT)

print(f"saved {OUT} {canvas.size}")
