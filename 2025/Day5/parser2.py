ranges = []
with open('input.txt', 'r') as f:
    for line in f:
        if line.strip() == '':
            break
        ranges.append(list(map(int, line.strip().split('-'))))

overlap = True
while overlap:
    overlap = False
    for i, r in enumerate(ranges):
        for j, r2 in enumerate(ranges):
            if i != j and (r[0] <= r2[0] <= r[1] or r[0] <= r2[1] <= r[1]):
                r[0] = min([r[0], r2[0]])
                r[1] = max([r[1], r2[1]])
                overlap = True
                del ranges[j]
                break

total = 0
for f in ranges:
    total += f[1] - f[0] + 1 # inclusive of endpoints

print(total)