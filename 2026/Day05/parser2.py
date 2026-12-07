import math

#fn = 'example.txt'
fn = 'input.txt'

buttons = []
with open(fn, 'r') as f:
    for line in f:
        buttons = line.strip().replace('[', '').replace(']', '').split(' ')

def pressButton(number, button):
    number = str(number)
    result = ''
    match button:
        case 'oct':
            quotient = int(number)
            while quotient > 0:
                remainder = quotient % 8
                quotient = int(quotient // 8)
                result = str(remainder) + result
        case 'bksp':
            if len(number) > 1:
                result = number[:-1]
        case _ if '->' in button:
            result = number.replace(*button.split('->'))
        case _ if button.startswith(('/', '*')):
            result = math.floor(eval(str(number) + button))
        case _:
            result = button if number == '0' else number + button

    if result == '':
        return 0

    return int(result)

processed = [0]
values = [0]
new = [0]
while len(values) > 0:
    for val in values:
        for button in buttons:
            result = pressButton(val, button)
            if result not in processed and len(str(result)) < 5:
                new.append(result)

        processed.append(val)

    processed = list(set(processed))

    new = list(set(new))
    values = new
    new = []

print(sum(processed))