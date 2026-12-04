fn = 'example.txt'
#fn = 'input.txt'

barcode = ''
with open(fn, 'r') as f:
    for line in f:
        barcode += line.strip()

matchingPatterns = []
def patternMatches(barcode, pattern):
    for i, c in enumerate(barcode):
        p = pattern[i % len(pattern)]
        if c != '?' and p != '?' and c != p:
            return False

    return True

colors = set(barcode)
if '?' in colors:
    colors.remove('?')

pattern = ''
for char in barcode:
    pattern += char

    if len(set(pattern)) == 1 and '?' in set(pattern):
        for color in colors:
            pattern = pattern[:-1] + color
            if patternMatches(barcode, pattern):
                break
        continue

    if patternMatches(barcode, pattern):
        print('Pattern found: ', pattern)
        print('Length: ', len(pattern))
        break
