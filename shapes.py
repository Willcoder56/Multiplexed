import matplotlib.pyplot as plt
import math

def make_grid(rows, cols, pitch): 
    points = []
    for r in range(rows):
        for c in range(cols):  
            points.append((c*pitch, r * pitch)) #saves location in cartisean cords (x,y) in mm
    return points

def show(points):
    xs = [p[0] for p in points]
    ys = [p[1] for p in points]
    plt.scatter(xs, ys)
    for i, (x, y) in enumerate(points):
        plt.text(x, y, str(i))          # write the LED number on each dot
    
    # Adapted from [1] LabEx, "Matplotlib Cheat Sheet," https://labex.io/cheatsheets/matplotlib (accessed Dec. 22, 2026)
    plt.gca().set_aspect("equal")       # stops the shape looking squashed

    plt.show()

def make_hex(n, pitch):
    points = []
    for q in range(-(n - 1), n):
        for r in range(-(n - 1), n):
            if abs(q + r) <= n - 1:          # keeps only the hexagon's shape
                x = pitch * (q + r / 2)
                y = pitch * (math.sqrt(3) / 2) * r
                points.append((x, y))
    return points

def make_ring(count, pitch):
    radius = pitch / (2 * math.sin(math.pi / count))
    points = []
    for i in range(count):
        angle = 2 * math.pi * i / count
        points.append((radius * math.cos(angle), radius * math.sin(angle))) #polar -> cartisan (x=rsin(theta), y=rcos(theta))
    return points

def star_corners(outer_radius, inner_ratio=0.382):
    corners = []
    for i in range(10):
        angle = math.pi / 2 + i * math.pi / 5          # first corner points up
        if i % 2 == 0:
            radius = outer_radius
        else:
            radius = outer_radius * inner_ratio
        corners.append((radius * math.cos(angle), radius * math.sin(angle)))
    return corners

def points_along_outline(corners, pitch):
    points = []
    for i in range(len(corners)):
        x1, y1 = corners[i]
        x2, y2 = corners[(i + 1) % len(corners)]       # % wraps the last corner to the first
        length = math.dist((x1, y1), (x2, y2))
        steps = max(1, round(length / pitch))
        for s in range(steps):                          # skip the far end; the next edge starts there
            t = s / steps
            points.append((x1 + t * (x2 - x1), y1 + t * (y2 - y1)))
    return points

star = points_along_outline(star_corners(30), 6.2)

show(star)