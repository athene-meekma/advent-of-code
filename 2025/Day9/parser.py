tiles = []
with open('input.txt', 'r') as f:
    for line in f:
        tile = tuple(map(int, line.strip().split(',')))
        tiles.append(tile)

def getArea(point1, point2):
    distX = abs(point1[0] - point2[0]) + 1
    distY = abs(point1[1] - point2[1]) + 1
    return distX * distY

maxArea = 0
for i, tile1 in enumerate(tiles):
    for j, tile2 in enumerate(tiles):
        if i != j:
            area = getArea(tile1, tile2)
            if area > maxArea:
                maxArea = area

print(maxArea)