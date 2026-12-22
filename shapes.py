def make_grid(rows, cols, pitch):
    points = []
    for r in range(rows):
        for c in range(cols):  
            points.append((c*pitch, r * pitch))
    return points

print(make_grid(8,12,4))                              