import math

fn = 'input.txt'
circuits = []
points = {}
allPoints = []
with open(fn, 'r') as f:
    for line in f:
        points[tuple(map(int, line.strip().split(',')))] = []
        allPoints.append(tuple(map(int, line.strip().split(','))))

for k, v in points.items():
    points[k] = allPoints.copy()
    points[k].remove(k)

r = 10 if fn == 'example.txt' else 1000

dists = {}
def getDist(point1, point2):
    key1 = str(point1)+'|'+str(point2)
    key2 = str(point2)+'|'+str(point1)
    if key1 in dists:
        return dists[key1]
    elif key2 in dists:
        return dists[key2]

    # dist = Squirt[(p1-q1)^2 + (p2-q2)^2 + (p3-q3)^2]
    p0 = (point1[0] - point2[0]) ** 2
    p1 = (point1[1] - point2[1]) ** 2
    p2 = (point1[2] - point2[2]) ** 2

    dist = math.sqrt(p0 + p1 + p2)
    dists[key1] = dist
    return dist

def consolidate():
    # Consolidate circuits
    combined = True
    while combined:
        combined = False
        for i, points in enumerate(circuits):
            circuits[i] = list(set(circuits[i])) # Make list unique

            for point in points:
                for j, points2 in enumerate(circuits):
                    if i != j and point in points2:
                        circuits[i] = [*points, *points2]
                        del circuits[j]
                        combined = True
                        break
                if combined: break

# Calculate all the distances
for point1, others in points.items():
    for i, point2 in enumerate(others):
        getDist(point1, point2)

# Sort them and grab the r shortest distances
sortedDists = dict(sorted(dists.items(), key=lambda item: item[1]))
shortest = dict(list(sortedDists.items())[:r])

# Create our circuits
for k, v in shortest.items():
    pairs = k.split('|')
    circuits.append(pairs)

# Consolidate to merge connecting values across circuits
consolidate()

# Get the longest 3 circuits and multiply for our value
result = 1
circuits = sorted(circuits, key=len, reverse=True)
for i in range(0, 3):
    print(circuits[i])
    result *= len(circuits[i])
print(result)