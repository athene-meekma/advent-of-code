fn = 'example.txt'
fn = 'input.txt'

seed = ''
passStart = 0
passLength = 0

with open(fn, 'r') as f:
    for line in f:
        parts = line.strip().split(': ')
        match parts[0]:
            case 'Seed':
                seed = parts[1]
            case 'Password start':
                passStart = int(parts[1])
            case 'Password length':
                passLength = int(parts[1])

print('Seed:', seed)
print('Password start:', passStart)
print('Password length:', passLength)

newSeed = seed

def appendChars(seed, n):
    start = n - 1
    end = n + start
    # Get chars from start to end, then reverse them
    newChars = seed[start:end][::-1]
    print('newChars:', newChars)

    return seed + newChars

n = 1
while len(newSeed) < (passStart + passLength):
    newSeed = appendChars(newSeed, n)
    print('newSeed:', newSeed)
    print('N:', n)
    n += 1

passStart = passStart - 1
print('Password:', newSeed[passStart:passStart+passLength])