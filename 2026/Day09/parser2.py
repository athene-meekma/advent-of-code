import curses, time, copy, sys

start_time = time.time()

sys.setrecursionlimit(20000)

fn = 'input.txt'

def getNode(grid, point, position):
    match(position):
        case 'up':
            (x, y) = (point[0], point[1] - 1)
        case 'down':
            (x, y) = (point[0], point[1] + 1)
        case 'left':
            (x, y) = (point[0] - 1, point[1])
        case 'right':
            (x, y) = (point[0] + 1, point[1])

    if y < 0 or y >= len(grid) or x < 0 or x >= len(grid[0]):
        return (x, y), '#'

    return (x, y), grid[y][x]

def getPossibleTraces(up, down, left, right):
    possible = []

    openUp = connects(up, 'up', True)
    openDown = connects(down, 'down', True)
    openLeft = connects(left, 'left', True)
    openRight = connects(right, 'right', True)

    up = connects(up, 'up')
    down = connects(down, 'down')
    left = connects(left, 'left')
    right = connects(right, 'right')

    if openUp and openLeft and not down and not right:
        possible.append('J')
    if openUp and openRight and not down and not left:
        possible.append('L')
    if openDown and openLeft and not up and not right:
        possible.append('7')
    if openDown and openRight and not up and not left:
        possible.append('F')
    if openUp and openDown and not left and not right:
        possible.append('|')
    if openLeft and openRight and not up and not down:
        possible.append('-')

    return possible

def connects(val, direction, withWild = False):
    if withWild and val == '.':
        return True

    match(direction):
        case 'up':
            return val in ('|', 'F', '7')
        case 'down':
            return val in ('|', 'J', 'L')
        case 'left':
            return val in ('-', 'F', 'L')
        case 'right':
            return val in ('-', 'J', '7')

def formsClosedLoop(grid, x, y, remaining, connectorPoints):
    if remaining <= 0:
        return False

    match(grid[y][x]):
        case '-':
            connector1, _ = getNode(grid, (x, y), 'left')
            connector2, _ = getNode(grid, (x, y), 'right')
        case '|':
            connector1, _ = getNode(grid, (x, y), 'up')
            connector2, _ = getNode(grid, (x, y), 'down')
        case 'J':
            connector1, _ = getNode(grid, (x, y), 'up')
            connector2, _ = getNode(grid, (x, y), 'left')
        case 'L':
            connector1, _ = getNode(grid, (x, y), 'up')
            connector2, _ = getNode(grid, (x, y), 'right')
        case 'F':
            connector1, _ = getNode(grid, (x, y), 'down')
            connector2, _ = getNode(grid, (x, y), 'right')
        case '7':
            connector1, _ = getNode(grid, (x, y), 'down')
            connector2, _ = getNode(grid, (x, y), 'left')
        case _:
            return None

    if connector1 not in connectorPoints:
        connector = connector1
    elif connector2 not in connectorPoints:
        connector = connector2
    else:
        return True # Loop closed

    connectorPoints.append(connector)
    trace = grid[connector[1]][connector[0]]
    if trace == '.':
        # See if the value can be determined now
        trace = getTrace(grid, connector[0], connector[1], False)
        if trace == '.':
            return None

        grid[connector[1]][connector[0]] = trace

    return formsClosedLoop(grid, connector[0], connector[1], remaining, connectorPoints)

def getTrace(grid, x, y, checkPossible = True):
    _, up = getNode(grid, (x, y), 'up')
    _, down = getNode(grid, (x, y), 'down')
    _, left = getNode(grid, (x, y), 'left')
    _, right = getNode(grid, (x, y), 'right')

    possibleTraces = getPossibleTraces(up, down, left, right)
    if len(possibleTraces) == 1:
        return possibleTraces[0]

    if not checkPossible or len(possibleTraces) > 2:
        return '.'

    remaining = sum(row.count('.') for row in grid)
    newPossible = possibleTraces.copy()
    for possible in possibleTraces:
        newGrid = copy.deepcopy(grid)
        newGrid[y][x] = possible

        result = formsClosedLoop(newGrid, x, y, remaining, [(x, y)])
        if result is True:
            newPossible.remove(possible)

        if len(newPossible) == 1:
            return newPossible[0]

    return '.'

def printScr(stdscr, y, x, val, override = False):
    try:
        if override:
            stdscr.addstr(y, x, val, curses.color_pair(3))
        elif val in ('#', '-', '|'):
            stdscr.addstr(y, x, val, curses.color_pair(3))
        elif val == '.':
            stdscr.addstr(y, x, val, curses.color_pair(1))
        else:
            stdscr.addstr(y, x, val, curses.color_pair(2))
    except curses.error:
        pass
    stdscr.refresh()

def calculateTime(grid):
    t = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}
    time = 0
    for y, row in enumerate(grid):
        for x, val in enumerate(row):
            if val not in t:
                continue
            factor = t[val] * (1 + y + (x * 1000))
            time += factor
    return time

grid = []
def main(stdscr):
    curses.start_color()
    curses.init_pair(1, curses.COLOR_MAGENTA, curses.COLOR_BLACK)
    curses.init_pair(2, curses.COLOR_CYAN, curses.COLOR_BLACK)
    curses.init_pair(3, curses.COLOR_WHITE, curses.COLOR_BLACK)

    with open(fn, 'r') as f:
        for y, line in enumerate(f):
            grid.append([])
            line = line.strip()
            for x, val in enumerate(line):
                printScr(stdscr, y, x, val)
                grid[y].append(val)

    foundNew = True
    while foundNew:
        foundNew = False
        for y, row in enumerate(grid):
            for x, val in enumerate(row):
                if val == '.':
                    trace = getTrace(grid, x, y)
                    if trace != '.':
                        foundNew = True
                        printScr(stdscr, y, x, trace)
                        grid[y][x] = trace

curses.wrapper(main)

print('Total time:', calculateTime(grid))
print("--- %s seconds ---" % (time.time() - start_time))