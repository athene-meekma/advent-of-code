import curses, time

grid = []
start = [0, 0]
with open('input.txt', 'r') as f:
    for line in f:
        if line.strip().find('S') != -1:
            start = [0, line.strip().find('S')]
        grid.append(list(line.strip()))

splits = []
def beam(stdscr, row, col):
    global splits

    for nextRow in range(row, len(grid)):
        if grid[nextRow][col] == '^':
            printScr(stdscr, nextRow, col, grid[nextRow][col], curses.color_pair(3))
            new1 = [nextRow, col - 1]
            new2 = [nextRow, col + 1]
            splits.append((nextRow, col))
            if col - 1 >= 0 and grid[nextRow][new1[1]] != '|':
                grid[nextRow][new1[1]] = '|'
                beam(stdscr, new1[0], new1[1]) # Split beam left
            if col + 1 < len(grid[0]) and grid[nextRow][new2[1]] != '|':
                grid[nextRow][new2[1]] = '|'
                beam(stdscr, new2[0], new2[1]) # Split beam right
            break
        else:
            grid[nextRow][col] = '|'
            printScr(stdscr, nextRow, col, grid[nextRow][col], curses.color_pair(2))

        printScr(stdscr, 0, len(grid[0])+2, 'Count '+str(len(set(splits))), curses.color_pair(3))
        #time.sleep(0.01)
    return True

def printScr(stdscr, y, x, val, color):
    try:
        stdscr.addstr(y, x, val, color)
    except curses.error:
        pass
    stdscr.refresh()

def main(stdscr):
    global grid, start

    # Start colors in curses
    curses.start_color()
    curses.init_pair(1, curses.COLOR_MAGENTA, curses.COLOR_BLACK)
    curses.init_pair(2, curses.COLOR_GREEN, curses.COLOR_BLACK)
    curses.init_pair(3, curses.COLOR_WHITE, curses.COLOR_BLACK)
    curses.init_pair(4, curses.COLOR_CYAN, curses.COLOR_BLACK)

    # Display initial grid
    for row in range(0, len(grid)):
        for col in range(0, len(grid[row])):
            printScr(stdscr, row,col, grid[row][col], curses.color_pair(1))

    done = False
    while 1:
        if not done:
            grid[start[0]][start[1] + 1]
            done = beam(stdscr, start[0], start[1])

curses.wrapper(main)