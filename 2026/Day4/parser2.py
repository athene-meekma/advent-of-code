#fn = 'example2.txt'
fn = 'input.txt'

barcode = ''
with open(fn, 'r') as f:
    for line in f:
        barcode += line.strip()

def patternMatches(barcode, pattern):
    length = len(pattern)
    for offset, p in enumerate(pattern):
        position = offset

        charsAtPos = ''
        while position < len(barcode):
            charsAtPos += barcode[position]
            position += length

        colors = set(charsAtPos)
        if '?' in colors:
            colors.remove('?')

        if len(colors) > 1:
            return False

    return True

pattern = ''
instructions = 0
for char in barcode:
    pattern += char

    if patternMatches(barcode, pattern):
        instructions = len(pattern)
        break

print('Total instructions: ', instructions)