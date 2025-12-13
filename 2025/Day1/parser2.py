direction = {
    'L': -1,
    'R': 1
}

fn = 'input.txt'

a = []
with open(fn, 'r') as f:
    for line in f:
        a.append(line.strip())

pos = 50
solution = 0

for move in a:
    modifier = direction[move[0]]
    clicks = move[1:]

    start = pos
    pos = int(pos + (modifier * int(clicks)))

    passesZero = 0
    if abs(pos) >= 100:
        passesZero = abs(int(pos / 100))

    if (start > 0 and pos < 0) or (start < 0 and pos > 0) or (passesZero == 0 and pos % 100 == 0):
        passesZero += 1

    pos = pos % 100

    solution += passesZero

print(solution)