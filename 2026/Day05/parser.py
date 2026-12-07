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

new = [0]
results = [0]
for press in range(1, 4):
    for result in results:
        for button in buttons:
            new.append(pressButton(result, button))

    new = list(set(new))
    results = new
    new = []

print(sum(results))