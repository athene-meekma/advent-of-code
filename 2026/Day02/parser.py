#fn = 'example.txt'
fn = 'input.txt'

with open(fn, "r") as file:
    program = file.readline().strip()

def getDist(command, offset):
    waypoints = 'roygbv'
    offset = offset % len(waypoints)
    distance = 0
    while True:
        for i, point in enumerate(waypoints[offset:], start=1):
            print(point)
            if command == point:
                return (distance + i,(offset + i) % len(waypoints))

        distance += len(waypoints) - offset
        offset = 0

offset = 1
total = 0
for command in program:
    distance, offset = getDist(command, offset)
    total += distance

print(total)
