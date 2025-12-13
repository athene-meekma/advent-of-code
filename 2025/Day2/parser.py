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

        if len(id) % 2 == 0:
            midpoint = len(id) // 2

            first = id[:midpoint]
            second = id[midpoint:]
            if(first == second):
                sum += int(id)
                print('Invalid! ', id)

print(sum)