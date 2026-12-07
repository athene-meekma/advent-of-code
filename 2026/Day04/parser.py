#fn = 'example.txt'
fn = 'input.txt'

barcodes = []
with open(fn, 'r') as f:
    for line in f:
        barcodes.append(line.strip())

def patternMatches(barcode, pattern):
    for i, c in enumerate(barcode):
        p = pattern[i % len(pattern)]
        if c != '?' and p != '?' and c != p:
            return False

    return True

def parseWild(barcode, colors, pattern):
    for i, char in enumerate(pattern):
        if char == '?':
            for color in colors:
                new_pattern = pattern[:i] + color + pattern[i+1:]

                if '?' in new_pattern:
                    match = parseWild(barcode, colors, new_pattern)
                    if match:
                        return match
                elif patternMatches(barcode, new_pattern):
                    return new_pattern
    return False

instructions = 0
for barcode in barcodes:
    colors = set(barcode)
    if '?' in colors:
        colors.remove('?')

    if not colors:
        instructions += 1
        continue

    pattern = ''
    for char in barcode:
        pattern += char

        if '?' in pattern:
            if patternMatches(barcode, pattern):
                # Pattern matches with wildcards
                match = parseWild(barcode, colors, pattern)
                if match:
                    instructions += len(match)
                    break
            continue

        if patternMatches(barcode, pattern):
            instructions += len(pattern)
            break

print('Total instructions: ', instructions)
