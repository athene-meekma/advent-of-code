#fn = 'example.txt'
fn = 'input.txt'

banks = []
with open(fn, 'r') as f:
    for line in f:
        banks.append(line.strip())

sum = 0
for bank in banks:
    jolt = '000000000000'

    lastPos = len(bank)
    for i, battery in enumerate(bank):
        start = max(0, 12 - (lastPos - i))

        for j in range(start, 12):
            if int(battery) > int(jolt[j]):
                jolt = jolt[:j] + battery + ('0' * (11 - j))
                break

    sum += int(jolt)

print(sum)