devices = {}
with open('input.txt', 'r') as f:
    for line in f:
        parts = line.strip().split()

        # Remove trailing ':' and set outputs
        devices[parts[0][:-1]] = parts[1:]

count = 0
def followPath(start, end):
    global count
    for output in devices[start]:
        if output == end:
            count += 1
            break
        followPath(output, end)
    return

# Start path at 'you' and end at 'out'
followPath('you', 'out')
print(count)