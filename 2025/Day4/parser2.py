grid = []
with open('input.txt', 'r') as f:
    for line in f:
        grid.append(line.strip())

moveable = 0
done = False
while not done:
    done = True
    for row in range(0, len(grid)):
        for col in range(0, len(grid[0])):
            if grid[row][col] == '@':
                surround = 0
                # Check if moveable
                for colPos in range(col - 1, col + 2):
                    for rowPos in range(row - 1, row + 2):
                        # If not the roll we're checking, index is valid, and value = @
                        if not (colPos == col and rowPos == row) \
                            and 0 <= colPos < len(grid[0]) and 0 <= rowPos < len(grid) \
                            and grid[rowPos][colPos] == '@':
                            surround += 1

                if(surround < 4):
                    done = False
                    moveable += 1
                    grid[row] = grid[row][:col] + 'x' + grid[row][col+1:]

print(moveable)