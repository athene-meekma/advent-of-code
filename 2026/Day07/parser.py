fn = 'example.txt'
fn = 'input.txt'

instructions = {}
with open(fn, 'r') as f:
    for line in f:
        parts = line.strip().split(' is ')
        instructions[parts[0]] = parts[1]

memoize = {}
def findCoordinate(letter):
    if letter in memoize:
        return memoize[letter]

    instruction = instructions[letter]
    coords = None
    if instruction.startswith('at'):
        coords = tuple(map(int, instruction.split(' ')[1].split(',')))
    elif instruction.startswith('between'):
        point1, point2 = instruction.split(' ')[1], instruction.split(' ')[3]

        point1 = findCoordinate(point1)
        point2 = findCoordinate(point2)

        coords = ((point1[0] + point2[0]) // 2, (point1[1] + point2[1]) // 2)
    elif 'from' in instruction:
        parts = instruction.split(' from ')

        fromPoint = findCoordinate(parts[1])
        move = tuple(map(int, parts[0].split(',')))

        coords = (fromPoint[0] + move[0], fromPoint[1] + move[1])
    else:
        print('Unknown instruction for', letter, ':', instruction)
        exit()

    memoize[letter] = coords
    return coords


#print('Instructions', instructions)

shovel = findCoordinate('SHOVEL')
print('Shovel coordinate:', shovel)
