import copy

#fn = 'example.txt'
fn = 'input.txt'

config = {}
with open(fn, 'r') as f:
    for line in f:
        id, connections = line.strip().split('-')
        config[id] = connections.split(',')

lightConfig = copy.deepcopy(config)
for light in config:
    connections = config[light]
    for connect in connections:
        if connect in lightConfig and light not in lightConfig[connect]:
            lightConfig[connect].append(light)
        elif connect not in lightConfig:
            lightConfig[connect] = [light]

def removeEdges(lightConfig):
    toRemove = []
    for config in lightConfig:
        if len(lightConfig[config]) <= 3:
            toRemove.append(config)

    for remove in toRemove:
        lightConfig.pop(remove, None)

    for config in lightConfig:
        for neighbor in list(lightConfig[config]):
            if neighbor in toRemove:
                lightConfig[config].remove(neighbor)

    return lightConfig


while len(lightConfig) > 1:
    lightConfig = removeEdges(lightConfig)

print('Middle:', lightConfig)