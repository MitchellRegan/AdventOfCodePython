# NOTE: Had to change the splits from '\\' to '/' due to changing environment to Linux
aocDate = [__file__.split('/')[-2][4:], __file__.split('/')[-1][3:-3]]
inFile = ""
testing = 0
if testing:
    inFile = '/'.join(__file__.split('/')[:-1]) + "/InputTestFiles/d" + aocDate[1] + "_test.txt"
else:
    inFile = '/'.join(__file__.split('/')[:-1]) + "/InputRealFiles/d" + aocDate[1] + "_real.txt"
import math
from collections import deque


def getInput():
    inpt = []

    with open(inFile, 'r') as f:
        for line in f:
            if line[-1] == '\n':
                line = line[:-1]
            inpt.append(line)
    
    return inpt
            

def solution1():
    inpt = getInput()
    numNodes = len(inpt)
    for i in range(numNodes):
        inpt[i] = [int(x) for x in inpt[i].split(',')]
    ans = 0

    dists = {} #key: int for distance between 2 nodes, value: tuple (node,node) for nodes that are at this distance
    for i in range(numNodes-1):
        for j in range(i+1, numNodes):
            left = tuple(inpt[i])
            right = tuple(inpt[j])
            #Euclidian distance formula for 3 dimensions
            x = abs(left[0]-right[0])**2
            y = abs(left[1]-right[1])**2
            z = abs(left[2]-right[2])**2
            dist = math.sqrt(x+y+z)
            dists.setdefault(dist, []).append((left,right))

    #Tracking edges that each node is connected to
    edges = {} #key: tuple for a node, value: list of connected nodes, min 0, max 2

    #Tracking which circuit each node is in
    numCircuits = 0
    nodeCircuit = {} #key: Node, value: int for which circuit ID number it belongs to

    sortedDists = [x for x in dists.keys()]
    sortedDists.sort()
    #Iterating through each distance pairing of nodes from shortest-to-longest until we hit the designated number of connections needed
    count = 0
    breakCount = 1000
    if testing:
        breakCount = 10
    for d in sortedDists:
        testing and print(d, ":", dists[d])
        #Iterating through each individual node pair, since there could be multiple with the same distance
        for pair in dists[d]:
            left,right = pair
            #testing and print("Checking out pair", left, right)
            edges.setdefault(left, [])
            edges.setdefault(right, [])

            #Adding each node to the other node's edge list
            edges[left].append(right)
            edges[right].append(left)

            #If neither node is in a circuit, it makes a new circuit
            if left not in nodeCircuit.keys() and right not in nodeCircuit.keys():
                nodeCircuit[left] = numCircuits
                nodeCircuit[right] = numCircuits
                testing and print("\t\tAdded to new circuit", numCircuits)
                numCircuits += 1
            #If the left node is in a circuit and the right isn't, the right node joins that circuit
            elif right not in nodeCircuit.keys():
                nodeCircuit[right] = nodeCircuit[left]
                testing and print("\t\tAdding right to circuit", nodeCircuit[left])
            #If the right node is in a circuit and the left isn't, the left node joins that circuit
            elif left not in nodeCircuit.keys():
                nodeCircuit[left] = nodeCircuit[right]
                testing and print("\t\tAdding left to circuit", nodeCircuit[right])
            #If both are already in different circuits, the one with the larger ID value are converted to the smaller one
            elif nodeCircuit[left] != nodeCircuit[right]:
                smallerCircuitID = min(nodeCircuit[left], nodeCircuit[right])
                #BFS from each node to change all adjacent ones to the smaller circuit ID
                testing and print("\t\tBoth in circuits, combining to smaller circuit", smallerCircuitID)
                q = deque()
                q.append(left)
                q.append(right)
                while len(q) > 0:
                    node = q.popleft()
                    if nodeCircuit[node] != smallerCircuitID:
                        nodeCircuit[node] = smallerCircuitID
                        for adj in edges[node]:
                            q.append(adj)
            else:
                testing and print("\t\tSame circuit, so ignoring")

        #Once we've made the max amount of connections, break the loop
        count += 1
        if count == breakCount:
            break

    #Counting the number of nodes in each circuit
    circuitSizes = {} #key: circuit ID int, value: number of nodes in this circuit
    for node in nodeCircuit.keys():
        circuitSizes.setdefault(nodeCircuit[node], 0)
        circuitSizes[nodeCircuit[node]] += 1

    #Getting the list of all circuit sizes from largest to smallest
    sizeList = [circuitSizes[x] for x in circuitSizes.keys()]
    sizeList.sort(reverse=True)

    return sizeList[0] * sizeList[1] * sizeList[2]


def solution2():
    inpt = getInput()
    numNodes = len(inpt)
    for i in range(numNodes):
        inpt[i] = [int(x) for x in inpt[i].split(',')]

    dists = {} #key: int for distance between 2 nodes, value: tuple (node,node) for nodes that are at this distance
    for i in range(numNodes-1):
        for j in range(i+1, numNodes):
            left = tuple(inpt[i])
            right = tuple(inpt[j])
            #Euclidian distance formula for 3 dimensions
            x = abs(left[0]-right[0])**2
            y = abs(left[1]-right[1])**2
            z = abs(left[2]-right[2])**2
            dist = math.sqrt(x+y+z)
            dists.setdefault(dist, []).append((left,right))

    #Tracking edges that each node is connected to
    edges = {} #key: tuple for a node, value: list of connected nodes, min 0, max 2

    #Tracking which circuit each node is in
    numCircuits = 0
    nodeCircuit = {} #key: Node, value: int for which circuit ID number it belongs to
    #Counting the number of nodes in each circuit
    circuitSizes = {} #key: circuit ID int, value: number of nodes in this circuit

    sortedDists = [x for x in dists.keys()]
    sortedDists.sort()
    #Iterating through each distance pairing of nodes from shortest-to-longest
    for d in sortedDists:
        testing and print(d, ":", dists[d])
        #Iterating through each individual node pair, since there could be multiple with the same distance
        for pair in dists[d]:
            left,right = pair
            #testing and print("Checking out pair", left, right)
            edges.setdefault(left, [])
            edges.setdefault(right, [])

            #Adding each node to the other node's edge list
            edges[left].append(right)
            edges[right].append(left)

            #If neither node is in a circuit, it makes a new circuit
            if left not in nodeCircuit.keys() and right not in nodeCircuit.keys():
                nodeCircuit[left] = numCircuits
                nodeCircuit[right] = numCircuits
                testing and print("\t\tAdded to new circuit", numCircuits)
                numCircuits += 1
                circuitSizes[nodeCircuit[left]] = 2
            #If the left node is in a circuit and the right isn't, the right node joins that circuit
            elif right not in nodeCircuit.keys():
                nodeCircuit[right] = nodeCircuit[left]
                testing and print("\t\tAdding right to circuit", nodeCircuit[left])
                circuitSizes[nodeCircuit[left]] += 1
            #If the right node is in a circuit and the left isn't, the left node joins that circuit
            elif left not in nodeCircuit.keys():
                nodeCircuit[left] = nodeCircuit[right]
                testing and print("\t\tAdding left to circuit", nodeCircuit[right])
                circuitSizes[nodeCircuit[right]] += 1
            #If both are already in different circuits, the one with the larger ID value are converted to the smaller one
            elif nodeCircuit[left] != nodeCircuit[right]:
                largerCircuitID = max(nodeCircuit[left], nodeCircuit[right])
                smallerCircuitID = min(nodeCircuit[left], nodeCircuit[right])

                #Combining all nodes from the smaller circuit into the larger one
                circuitSizes[smallerCircuitID] += circuitSizes[largerCircuitID]
                circuitSizes.pop(largerCircuitID)

                #BFS from each node to change all adjacent ones to the smaller circuit ID
                testing and print("\t\tBoth in circuits, moving all from circuit", largerCircuitID, "to circuit", smallerCircuitID)
                q = deque()
                q.append(left)
                q.append(right)
                while len(q) > 0:
                    node = q.popleft()
                    if nodeCircuit[node] != smallerCircuitID:
                        nodeCircuit[node] = smallerCircuitID
                        for adj in edges[node]:
                            q.append(adj)

            #Once all nodes are in a single circuit, we break
            if len(circuitSizes.keys()) == 1:
                k = [x for x in circuitSizes.keys()][0]
                if circuitSizes[k] == numNodes:
                    testing and print("---- Circuit", k, "has", circuitSizes[k], "nodes")
                    testing and print("-------- Last nodes:", left, "and", right)
                    #Answer is the product of the x coords for the last nodes to be connected
                    return left[0] * right[0]


print("Year " + aocDate[0] + " Day " + aocDate[1] + " solution part 1:", solution1())
print("Year " + aocDate[0] + " Day " + aocDate[1] + " solution part 2:", solution2())