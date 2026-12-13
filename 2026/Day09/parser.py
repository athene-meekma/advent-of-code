import curses
import time

fn = 'example.txt'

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
        return '#'

    return grid[y][x]

def connects(val, direction):
    match(direction):
        case 'up':
            return val in ('|', 'F', '7')
        case 'down':
            return val in ('|', 'J', 'L')
        case 'left':
            return val in ('-', 'F', 'L')
        case 'right':
            return val in ('-', 'J', '7')

def notConnects(val, direction):
    match(direction):
        case 'up':
            return val in ('#', '-', 'J', 'L')
        case 'down':
            return val in ('#', '-', 'F', '7')
        case 'left':
            return val in ('#', '|', 'J', '7')
        case 'right':
            return val in ('#', '|', 'F', 'L')

def getTrace(up, down, left, right):
    if (connects(up, 'up') and connects(left, 'left')) or (notConnects(down, 'down') and notConnects(right, 'right')):
        return 'J'
    if (connects(up, 'up') and connects(right, 'right')) or (notConnects(down, 'down') and notConnects(left, 'left')):
        return 'L'
    if (connects(down, 'down') and connects(left, 'left')) or (notConnects(up, 'up') and notConnects(right, 'right')):
        return '7'
    if (connects(down, 'down') and connects(right, 'right')) or (notConnects(up, 'up') and notConnects(left, 'left')):
        return 'F'
    if (connects(up, 'up') and connects(down, 'down')) or (notConnects(left, 'left') and notConnects(right, 'right')):
        return '|'
    if (connects(left, 'left') and connects(right, 'right')) or (notConnects(up, 'up') and notConnects(down, 'down')):
        return '-'

    return '.'

def printScr(stdscr, y, x, val):
    try:
        if val in ('#', '-', '|'):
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
    gridSize = len(grid)
    line = gridSize
    while foundNew:
        foundNew = False
        for y, row in enumerate(grid):
            for x, val in enumerate(row):
                if val == '.':
                    pos = {'up': None, 'down': None, 'left': None, 'right': None}
                    for direction in pos:
                        pos[direction] = getNode(grid, (x, y), direction)
                    trace = getTrace(pos['up'], pos['down'], pos['left'], pos['right'])
                    if trace != '.':
                        foundNew = True
                        printScr(stdscr, y, x, trace)
                        grid[y][x] = trace
                line += 1
            #time.sleep(0.01)
        line = gridSize

        #if not foundNew:
        #    time.sleep(100)

curses.wrapper(main)

print('Total time:', calculateTime(grid))