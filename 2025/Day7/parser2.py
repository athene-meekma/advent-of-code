import curses

grid = []
processed = {}
def beam(stdscr, row, col):
    if (row, col) in processed: # memoize
        return processed[(row, col)]

    for nextRow in range(row, len(grid)):
        if grid[nextRow][col] == '^':
            printScr(stdscr, nextRow, col, grid[nextRow][col], curses.color_pair(3))

            if col - 1 >= 0:
                count1 = beam(stdscr, nextRow, col-1) # Split beam left

            if col + 1 < len(grid[0]):
                count2 = beam(stdscr, nextRow, col+1) # Split beam right

            count = count1 + count2
            break
        else:
            count = 1
            grid[nextRow][col] = '|'
            printScr(stdscr, nextRow, col, grid[nextRow][col], curses.color_pair(2))

    processed[(row, col)] = count
    return count

def printScr(stdscr, y, x, val, color):
    try:
        stdscr.addstr(y, x, val, color)
    except curses.error:
        pass
    stdscr.refresh()

def main(stdscr):
    global grid

    # Start colors in curses
    curses.start_color()
    curses.init_pair(1, curses.COLOR_MAGENTA, curses.COLOR_BLACK)
    curses.init_pair(2, curses.COLOR_GREEN, curses.COLOR_BLACK)
    curses.init_pair(3, curses.COLOR_WHITE, curses.COLOR_BLACK)

    # Display initial grid
    with open('input.txt', 'r') as f:
        for row, line in enumerate(f):
            if line.strip().find('S') != -1:
                start = [0, line.strip().find('S')]

            grid.append(list(line.strip()))
            printScr(stdscr, row, 0, line.strip(), curses.color_pair(1))

    done = False
    while 1:
        if not done:
            done = True
            printScr(stdscr, 0, len(grid[0])+2, 'Count: '+str(beam(stdscr, start[0], start[1])), curses.color_pair(3))

curses.wrapper(main)