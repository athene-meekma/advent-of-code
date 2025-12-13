def pressButton(status, button):
    for light in button:
        status[light] = (status[light] + 1) % 2
    return status


def pressButtons(buttons, status, presses = 1, pressed = []):
    global minPresses, lights

    for i, button in enumerate(buttons):
        newPressed = pressed.copy()
        newPressed.append(button)
        newStatus = pressButton(status.copy(), button)

        if newStatus == lights:
            if presses < minPresses:
                minPresses = presses
        elif presses + 1 < minPresses:
            # Prevent repeating combos by removing the already processed button(s)
            newButtons = buttons[i+1:]
            pressButtons(newButtons, newStatus, presses + 1, newPressed)

total = 0
with open('input.txt', 'r') as f:
    for line in f:
        buttons = []
        parts = line.strip().split()
        lights = list(parts[0][1:-1])

        for i, light in enumerate(lights):
            lights[i] = 0 if light == '.' else 1

        for i in range(1, len(parts)-1):
            button = eval(parts[i])
            button = [button] if isinstance(button, int) else list(button)
            buttons.append(button)

        status = [0] * len(lights)
        minPresses = len(buttons)
        pressButtons(buttons, status)

        total += minPresses

print(total)