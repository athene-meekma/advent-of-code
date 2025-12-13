#fn = 'example.txt'
fn = 'input.txt'

rows = []
with open(fn, 'r') as f:
    for line in f:
        rows.append(line.strip())

newRows = rows.copy()
moveable = 0
for rowNum, row in enumerate(rows):
    for colNum, paper in enumerate(row):
        if(paper == '@'):
            surround = 0
            # Check if moveable
            for colPos in range(colNum - 1, colNum + 2):
                for rowPos in range(rowNum - 1, rowNum + 2):
                    if not (colPos == colNum and rowPos == rowNum) and 0 <= colPos < len(row) and 0 <= rowPos < len(rows) and rows[rowPos][colPos] == '@':
                        surround += 1

            if(surround < 4):
                moveable += 1
                newRows[rowNum] = newRows[rowNum][:colNum] + 'x' + newRows[rowNum][colNum+1:]

    print(newRows[rowNum])
print(moveable)