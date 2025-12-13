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
    combined = True
    while combined:
        combined = False
        for i, circuit1 in enumerate(circuits):
            circuits[i] = list(set(circuits[i])) # Make circuit unique

            for point in circuit1:
                for j, circuit2 in enumerate(circuits):
                    if i != j and point in circuit2:
                        circuits[i] = [*circuit1, *circuit2] # Combine 2 circuits
                        del circuits[j]
                        combined = True
                        break
            if combined: break

# Calculate all the distances
for point1, others in points.items():
    for i, point2 in enumerate(others):
        getDist(point1, point2)

# Sort by distance
sortedDists = dict(sorted(dists.items(), key=lambda item: item[1]))

# Create our circuits
for k, v in sortedDists.items():
    pairs = list(map(eval, k.split('|'))) # Convert key back to tuples

    circuits.append(pairs)
    consolidate() # Consolidate to merge connecting values across circuits

    # If all in one circuit
    if len(circuits[0]) == len(allPoints):
        print(pairs[0][0] * pairs[1][0])
        break