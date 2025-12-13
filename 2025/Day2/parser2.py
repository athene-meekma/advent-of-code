import re

#fn = 'example.txt'
fn = 'input.txt'

input = ''
with open(fn, 'r') as f:
    for line in f:
        input += line.strip()

ranges = input.split(',')

sum = 0
for r in ranges:
    start, end = r.split('-')

    for id in range(int(start), int(end) + 1):
        id = str(id)

        maxMidpoint = len(id) // 2

        for midpoint in range(1, maxMidpoint + 1):
            pattern = id[:midpoint]

            if re.match(r'^(' + pattern + r')+$', id):
                sum += int(id)
                break

print(sum)