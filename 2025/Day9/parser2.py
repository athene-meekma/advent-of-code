from shapely.geometry import Point, Polygon

tiles = []
rows = {}
cols = {}
tiles = []
with open('input.txt', 'r') as f:
    for line in f:
        tile = tuple(map(int, line.strip().split(',')))
        tiles.append(tile)

tiles.append(tiles[0])
polygon = Polygon(tiles)

def getArea(point1, point2):
    point3 = (point1[0], point2[1])
    point4 = (point2[0], point1[1])
    poly = Polygon([point1, point3, point2, point4, point1])

    if not polygon.contains(poly):
        return 0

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
