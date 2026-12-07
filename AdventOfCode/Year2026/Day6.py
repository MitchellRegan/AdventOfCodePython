aocDate = [__file__.split('/')[-2][4:], __file__.split('/')[-1][3:-3]]
inFile = ""
testing = 1
if testing:
    inFile = '/'.join(__file__.split('/')[:-1]) + "/InputTestFiles/d" + aocDate[1] + "_test.txt"
else:
    inFile = '/'.join(__file__.split('/')[:-1]) + "/InputRealFiles/d" + aocDate[1] + "_real.txt"


def getInput():
    inpt = {}

    with open(inFile, 'r') as f:
        for line in f:
            line = line.strip().split('-')
            node = int(line[0])
            connections = set([int(_) for _ in line[1].split(',')])
            inpt.setdefault(node, set())
            inpt[node] = inpt[node].union(connections)

            # Making sure each connection is defined for both nodes
            for c in connections:
                inpt.setdefault(c, set())
                inpt[c].add(node)
    
    return inpt
            

def solution1():
    inpt = getInput()

    # Dict where key = int for node ID, value = minimum number of steps the node is from an edge of the square
    nodeDists = {}
    # List of all node IDs left to check for distance, starting with the corner points (only 2 connections)
    nodes = [_ for _ in inpt.keys() if len(inpt[_]) == 2]
    for n in nodes:
        nodeDists[n] = 0
    
    while nodes:
        n = nodes.pop(0)
        # For every connected node, set its distance to 1 further than this node if it hasn't been seen yet
        for c in inpt[n]:
            if c not in nodeDists.keys():
                nodeDists[c] = nodeDists[n] + 1
                nodes.append(c)

    # The center-most node is the one with the furthest distance from all corners
    for n in nodeDists:
        print(f"{n}: {nodeDists[n]}")
    return [_ for _ in nodeDists.keys() if nodeDists[_] == max(nodeDists.values())][0]

    
def solution2():
    inpt = getInput()

    # Dict where key = int for node ID, value = minimum number of steps the node is from an edge of the square
    nodeDists = {}
    # List of all node IDs left to check for distance, starting with the corner points (only 2 connections)
    nodes = [_ for _ in inpt.keys() if len(inpt[_]) == 2]
    for n in nodes:
        nodeDists[n] = 0
    testing and print(f"Corner nodes: {nodes}")
    
    while nodes:
        n = nodes.pop(0)
        # For every connected node, set its distance to 1 further than this node if it hasn't been seen yet
        for c in inpt[n]:
            if c not in nodeDists.keys():
                nodeDists[c] = nodeDists[n] + 1
                nodes.append(c)

    # The center-most node is the one with the furthest distance from all corners
    for n in nodeDists:
        print(f"{n}: {nodeDists[n]}")
    return [_ for _ in nodeDists.keys() if nodeDists[_] == max(nodeDists.values())][0]


print("Year " + aocDate[0] + " Day " + aocDate[1] + " solution part 1:", solution1())
print("Year " + aocDate[0] + " Day " + aocDate[1] + " solution part 2:", solution2())