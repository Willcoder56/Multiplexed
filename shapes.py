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

grid = make_hex(9, 6)
print(len(grid)) 
show(grid)