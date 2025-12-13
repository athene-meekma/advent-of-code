direction = {
    'L': -1,
    'R': 1
}

#fn = 'example.txt'
fn = 'input.txt'

a = []
with open(fn, 'r') as f:
    for line in f:
        a.append(line.strip())

pos = 50
solution = 0

for move in a:
    modifier = direction[move[0]]
    rest = move[1:]

    pos = (pos + (modifier * int(rest))) % 100

    if pos == 0:
        solution+= 1

print(solution)