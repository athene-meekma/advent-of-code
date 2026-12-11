fn = 'example.txt'
fn = 'input.txt'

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

passStart = passStart + 100000000000000

def getNewChars(seed, n):
    start = n - 1
    end = n + start
    # Get n chars from offset n reversed
    return seed[start:end][::-1]

# Required N is the N we need to have a seed containing password
requiredN = 0
total = len(seed)
while total < (passStart + passLength - 1):
    requiredN += 1
    total += requiredN

print('Required N:', requiredN)
print('Total seed length:', total)

n = 0
# Need a seed length of N offset + N length to produce the end of seed
while len(seed) < (requiredN * 2):
    n += 1
    seed += getNewChars(seed, n)

endSeed = ''
while len(endSeed) < (total - passStart + 1):
    endSeed = getNewChars(seed, requiredN) + endSeed
    requiredN -= 1

start = len(endSeed) - (total - passStart + 1)
print('Password:', endSeed[start:start+passLength])