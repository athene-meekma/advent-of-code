from z3 import *

total = 0
with open('input.txt', 'r') as f:
    for line in f:
        o = Optimize()

        parts = line.strip().split()
        voltage = list(map(int, parts[-1][1:-1].split(',')))

        buttons = []
        for i in range(1, len(parts)-1):
            button = eval(parts[i])
            button = [button] if isinstance(button, int) else list(button)
            buttons.append(button)

        presses = []
        sums = [0 for _ in range(len(voltage))]
        for i in range(len(buttons)):
            # Presses for this button must be 0 or more
            presses.append(Int('presses%d' %i))
            o.add(presses[i] >= 0)

            for pos in buttons[i]:
                # Total presses for each position
                sums[pos] += (presses[i])

        for s in range(len(sums)):
            # Sum of each pressed position must = voltage for that position
            o.add(Sum(sums[s]) == voltage[s])

        o.minimize(Sum(presses))
        if o.check() == sat:
            model = o.model()

        for press in presses:
            total += model[press].as_long()

print(total)