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

grid = make_grid(6, 6, 10)
print(len(grid)) 
show(grid)