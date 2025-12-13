#fn = 'example.txt'
fn = 'input.txt'

banks = []
with open(fn, 'r') as f:
    for line in f:
        banks.append(line.strip())

sum = 0
for bank in banks:
    digit1 = 0
    digit2 = 0
    lastPos = len(bank) - 1
    for i, battery in enumerate(bank):
        if i != lastPos and int(battery) > digit1:
            digit1 = int(battery)
            digit2 = 0
        elif int(battery) > digit2:
            digit2 = int(battery)

    sum += int(str(digit1) + str(digit2))

print(sum)