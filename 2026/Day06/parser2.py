import copy, math

fn = 'example.txt'
fn = 'input.txt'

config = {}
with open(fn, 'r') as f:
    for line in f:
        id, connections = line.strip().split('-')
        config[id] = connections.split(',')

lightConfig = copy.deepcopy(config)
for light in config:
    connections = config[light]
    for connect in connections:
        if connect in lightConfig and light not in lightConfig[connect]:
            lightConfig[connect].append(light)
        elif connect not in lightConfig:
            lightConfig[connect] = [light]

# Get one outside corner to start from
for config in lightConfig:
    if len(lightConfig[config]) == 2:
        topLeftCorner = config
        topStartPoint = lightConfig[topLeftCorner][0] # Pick a direction to go
        break

def getInnerCorner(outerCorner, lightConfig):
    neighbor1 = lightConfig[outerCorner][0]
    neighbor2 = lightConfig[outerCorner][1]
    innerCorner = list(set(lightConfig[neighbor1]) & set(lightConfig[neighbor2]))
    innerCorner.remove(outerCorner)
    innerCorner = innerCorner[0]

    return innerCorner

def getCoordinates(light, position, distFromEdge, xSize, ySize):
    removedLengthX = math.floor((originalSize - xSize) / 2)
    removedLengthY = math.floor((originalSize - ySize) / 2)

    match(position):
        case 'top':
            return (distFromEdge + removedLengthX, removedLengthY)
        case 'right':
            return (xSize + removedLengthX, removedLengthY + distFromEdge)
        case 'bottom':
            return (originalSize - distFromEdge - removedLengthX, originalSize - removedLengthY)
        case 'left':
            return (removedLengthX, originalSize - distFromEdge - removedLengthY + 1)

def removeEdge(position, startCorner, lightConfig):
    global topLeftCorner, topStartPoint, xSize, ySize, innerCorner

    nextPoint = topStartPoint if position == 'top' else lightConfig[startCorner][0]
    toRemove = [startCorner, nextPoint]

    if position == 'top' and topLeftCorner in lookingFor:
        coordinates[topLeftCorner] = getCoordinates(topLeftCorner, position, 0, xSize, ySize)

    num = 1 # Start from 1 to account for corner
    if nextPoint in lookingFor:
        coordinates[nextPoint] = getCoordinates(nextPoint, position, num, xSize, ySize)

    if xSize == 1 and ySize == 0:
        # Hit the middle of grid, GTFO
        return lightConfig, None

    foundCorner = False
    while not foundCorner:
        for neighbor in lightConfig[nextPoint]:
            if neighbor in toRemove or neighbor == innerCorner:
                # Already processed or this is the inner corner
                continue

            if 2 <= len(lightConfig[neighbor]) <= 3:
                num += 1

            if neighbor in lookingFor:
                coordinates[neighbor] = getCoordinates(neighbor, position, num, xSize, ySize)

            if len(lightConfig[neighbor]) == 3: # Edge point
                nextPoint = neighbor
                toRemove.append(nextPoint)
            elif len(lightConfig[neighbor]) == 2: # Corner point
                nextCorner = neighbor
                foundCorner = True
                break

    if position == 'left':
        # Remove top point of left edge
        toRemove.append(nextCorner)
        for neighbor in lightConfig[nextCorner]:
            if neighbor in toRemove:
                continue # This is the previous point on left side

            nextCorner = neighbor # This is the new top left corner
            break

        # Find next starting point (right neighbor)
        for nextNeighbor in lightConfig[nextCorner]:
            if nextNeighbor == topLeftCorner:
                continue
            if len(lightConfig[nextNeighbor]) == 3:
                topStartPoint = nextNeighbor
                break
        topLeftCorner = nextCorner
    else:
        innerCorner = getInnerCorner(nextCorner, lightConfig)

    for remove in toRemove:
        lightConfig.pop(remove, None)

    # Remove edge points from the ones they touch
    for config in lightConfig:
        for neighbor in list(lightConfig[config]):
            if neighbor in toRemove:
                lightConfig[config].remove(neighbor)

    if position == 'left' or position == 'right':
        xSize -= 1
    else:
        ySize -= 1

    return lightConfig, nextCorner

if fn == 'input.txt':
    lookingFor = ['1', '2', '3', '2026']
else:
    lookingFor = ['1', '2', '3', '7']

originalSize = int(math.sqrt(len(lightConfig))) - 1
ySize = xSize = originalSize
innerCorner = getInnerCorner(topLeftCorner, lightConfig)
coordinates = {key: None for key in lookingFor}

positions = ['top', 'right', 'bottom', 'left']
position = positions[0]
corner = topLeftCorner
while corner is not None:
    lightConfig, corner = removeEdge(position, corner, lightConfig)
    position = positions[(positions.index(position) + 1) % len(positions)]

expected = {
    '1': (47,30),
    '2': (29,59),
    '3': (56,35),
}

if fn == 'example.txt':
    expected = {
        '1': (11,20),
        '2': (10,22),
        '3': (12,20),
    }

center = int(originalSize / 2)
def rotateAndGetDiff(x, y, degrees, expected):
    match degrees:
        case 90:
            (x, y) = (center + (y - center), center - (x - center))
        case 180:
            (x, y) = (2*center - x, 2*center - y)
        case 270:
            (x, y) = (center - (y - center), center + (x - center))

    if expected is None:
        return [(x, y),  None]

    return [(x, y), (expected[0] - x, expected[1] - y)]

# Get possible coordinates for all orientations of grid
rotations = {key: {} for key in coordinates}
for key in coordinates:
    x, y = coordinates[key]

    rotations[key]['original'] = rotateAndGetDiff(x, y, 0, expected.get(key))
    rotations[key]['rotate90'] = rotateAndGetDiff(x, y, 90, expected.get(key))
    rotations[key]['rotate180'] = rotateAndGetDiff(x, y, 180, expected.get(key))
    rotations[key]['rotate270'] = rotateAndGetDiff(x, y, 270, expected.get(key))

    rotations[key]['flip'] = rotateAndGetDiff(y, x, 0, expected.get(key))
    rotations[key]['flipRotate90'] = rotateAndGetDiff(y, x, 90, expected.get(key))
    rotations[key]['flipRotate180'] = rotateAndGetDiff(y, x, 180, expected.get(key))
    rotations[key]['flipRotate270'] = rotateAndGetDiff(y, x, 270, expected.get(key))

# Point we're looking for
targetKey = list(rotations.keys())[-1]

for r in rotations['1'].keys():
    allSame = True
    previousDiff = None
    for key in rotations:
        if key == targetKey:
            continue
        coords, diff = rotations[key][r]
        if previousDiff is not None and diff != previousDiff:
            allSame = False
            break
        if diff is not None:
            previousDiff = diff
    if allSame:
        print('Rotation', r, 'has the same diff for all keys', previousDiff)
        print((rotations[targetKey][r][0][0] + previousDiff[0], rotations[targetKey][r][0][1] + previousDiff[1]))