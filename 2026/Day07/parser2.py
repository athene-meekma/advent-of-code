import sympy as sp

#fn = 'example.txt'
fn = 'input.txt'

mySymbols = {}
def buildEquation(letter, instruction):
    letterX = letter + 'X'
    letterY = letter + 'Y'
    if letterX not in mySymbols:
        mySymbols[letterX] = sp.symbols(letterX)
    if letterY not in mySymbols:
        mySymbols[letterY] = sp.symbols(letterY)

    if instruction.startswith('at'):
        coords = tuple(map(int, instruction.split(' ')[1].split(',')))

        return [
            sp.Eq(mySymbols[letterX], coords[0]),
            sp.Eq(mySymbols[letterY], coords[1])
        ]

    if instruction.startswith('between'):
        point1, point2 = instruction.strip('between ').split(' and ')

        point1X = point1 + 'X'
        if point1X not in mySymbols: mySymbols[point1X] = sp.symbols(point1X)
        point1Y = point1 + 'Y'
        if point1Y not in mySymbols: mySymbols[point1Y] = sp.symbols(point1Y)

        point2X = point2 + 'X'
        if point2X not in mySymbols: mySymbols[point2X] = sp.symbols(point2X)
        point2Y = point2 + 'Y'
        if point2Y not in mySymbols: mySymbols[point2Y] = sp.symbols(point2Y)

        return [
            sp.Eq((mySymbols[point1X] + mySymbols[point2X]) / 2, mySymbols[letterX]),
            sp.Eq((mySymbols[point1Y] + mySymbols[point2Y]) / 2, mySymbols[letterY])
        ]

    if 'from' in instruction:
        move, point = instruction.split(' from ')
        move = tuple(map(int, move.split(',')))

        pointX = point + 'X'
        if pointX not in mySymbols: mySymbols[pointX] = sp.symbols(pointX)
        pointY = point + 'Y'
        if pointY not in mySymbols: mySymbols[pointY] = sp.symbols(pointY)

        return [
            sp.Eq(mySymbols[pointX] + move[0], mySymbols[letterX]),
            sp.Eq(mySymbols[pointY] + move[1], mySymbols[letterY])
        ]

    print('Unexpected value encountered', letter, instruction)
    exit()

equations = []
with open(fn, 'r') as f:
    for line in f:
        parts = line.strip().split(' is ')
        equations.extend(buildEquation(parts[0], parts[1]))

solution = sp.linsolve(equations, list(mySymbols.values()))

find = 'X'
if solution:
    sol = dict(zip(mySymbols.values(), next(iter(solution))))
    print(str(sol[mySymbols[find+'X']]) + ',' + str(sol[mySymbols[find+'Y']]))
else:
    print('No solution found')