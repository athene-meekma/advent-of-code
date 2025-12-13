eqs = []
with open('example.txt', 'r') as f:
    for line in f:
        eqs.append(line.strip().split())

sums = [0] * len(eqs[0])
for i in range(0, len(eqs) - 1):
    for j in range(0, len(eqs[0])):
        sums[j] = eqs[i][j] if sums[j] == 0 else eval(str(sums[j]) + str(eqs[len(eqs)-1][j] +  str(eqs[i][j])))

print(sum(sums))