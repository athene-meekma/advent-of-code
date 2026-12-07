#fn = 'example.txt'
fn = 'input.txt'

nums = []
with open(fn, 'r') as f:
    for line in f:
        nums.append(int(line.strip()))

counts = {}
for num in nums:
    counts[num] = counts.get(num, 0) + 1

counts = sorted(counts.items(), key=lambda x: x[1], reverse=True)

total = 1;
for i in range(3):
    total *= counts[i][0]

print(total)