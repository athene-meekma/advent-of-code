sum = 0
with open('input.txt', 'r') as f:
    lines = f.readlines()

    op = ''
    vals = []
    for pos in range(0, len(lines[0]) - 1):
        val = ''
        for i in range(0, len(lines)):
            if i == len(lines) - 1 and op == '':
                op = lines[i][pos]
            else:
                val += lines[i][pos]

        if val.strip() == '':
            # Empty column, starting next equation
            sum += eval(op.join(vals))
            op = ''
            vals = []
        else:
            vals.append(val.strip())

sum += eval(op.join(vals))
print(sum)