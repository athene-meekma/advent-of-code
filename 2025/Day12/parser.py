import curses, time

doPresents = True
presents = []
shapes = []
with open('input.txt', 'r') as f:
    for line in f:
        line = line.strip()

        if 'x' in line: # Parsing shapes
            shape, contents = line.split(': ')
            contents = list(map(int, contents.split(' ')))
            width, height = map(int, shape.split('x'))
            s = []
            for i in range(0, height):
                s.append(list('.' * width))
            shapes.append({'shape': s, 'contents': contents})
            doPresents = False
        elif doPresents and ':' in line: #Starting new present
            index = int(line[:-1])
            presents.append([])
        elif doPresents and line != '': # Add to present shape
            presents[index].append(list(line))

fits = 0
# Check if fully filled present shape fits
for i, shape in enumerate(shapes):
    width = len(shape['shape'])
    height = len(shape['shape'][0])

    area = 0
    for p in range(len(shape['contents'])):
        count = shape['contents'][p] # Count of this present shape
        area += count * 9 # 9 = max size since all are 3x3

    if area <= (width*height):
        fits += 1

print(fits)