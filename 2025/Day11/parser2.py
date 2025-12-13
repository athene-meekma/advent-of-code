devices = {}
with open('input.txt', 'r') as f:
    for line in f:
        parts = line.strip().split()

        # Remove trailing ':' and set outputs
        devices[parts[0][:-1]] = parts[1:]

counts = {}
def followPath(start, end):
    if (start, end) in counts: return counts[(start, end)]

    count = 0
    for output in devices[start]:
        if output == end:
            count += 1
            break
        if output == 'out':
            break
        count += followPath(output, end)

    counts[(start, end)] = count
    return count

# Start path at 'you' and end at 'out'
count1 = followPath('svr', 'fft')
#print(count1)
count2 = followPath('fft', 'dac')
#print(count2)
count3 = followPath('dac', 'out')
#print(count3)

print(count1 * count2 * count3)