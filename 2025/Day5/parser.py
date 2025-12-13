var = ranges = []
ingredients = []
with open('input.txt', 'r') as f:
    for line in f:
        if line.strip() == '':
            var = ingredients
        else:
            var.append(line.strip().split('-') if line.find('-') >= 0 else line.strip())

print(ranges)
print(ingredients)

fresh = []
count = 0
for ingredient in ingredients:
    for r in ranges:
        if int(r[0]) <= int(ingredient) <= int(r[1]):
            fresh.append(ingredient)
            count += 1
            break

print(fresh)
print(count)