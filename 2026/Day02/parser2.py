fn = 'input.txt'

with open(fn, "r") as file:
    program = file.readline().strip()

def getDist(command, offset):
    waypoints = 'roygbv'
    offset = offset % len(waypoints)
    distance = 0
    while True:
        for i, point in enumerate(waypoints[offset:], start=1):
            if command == point:
                return (distance + i, (offset + i) % len(waypoints))

        distance += len(waypoints) - offset
        offset = 0

reverse = 'rvbgyo'
newProgram = ''

for point in reverse:
    if point in program:
        newProgram += point * program.count(point)
        program = program.replace(point, '')

total = 0
for command in newProgram:
    distance, offset = getDist(command, offset ?? 1)
    total += distance

print(total)