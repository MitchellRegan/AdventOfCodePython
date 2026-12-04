aocDate = [__file__.split('/')[-2][4:], __file__.split('/')[-1][3:-3]]
inFile = ""
testing = 0
if testing:
    inFile = '/'.join(__file__.split('/')[:-1]) + "/InputTestFiles/d" + aocDate[1] + "_test.txt"
else:
    inFile = '/'.join(__file__.split('/')[:-1]) + "/InputRealFiles/d" + aocDate[1] + "_real.txt"


def getInput():
    inpt = []

    with open(inFile, 'r') as f:
        for line in f:
            inpt.append(line.strip())
    
    return inpt
            

def solution1():
    inpt = getInput()

    allNodes = set()
    nodeGrid = []
    # Dict where key = int for each node x coordinate, and value = list of nodes with that x coord, sorted in ascending y coords
    xValues = {}

    for r in range(len(inpt)):
        newRow = []
        for c in range(len(inpt[r])):
            if inpt[r][c] == '#':
                node = (c,r)
                newRow.append(node)
                allNodes.add(node)
        nodeGrid.append(newRow)

    ans = 0
    # Going through each node in the grid that can be a valid top-left corner of a
    # square (ignoring the right-most column and top row).
    for r in range(len(nodeGrid)-1):
        for c in range(len(nodeGrid[r])-1):
            bottomLeft = nodeGrid[r][c]
            # Getting each node in the same row that's to the right of the current node
            for n in range(c+1, len(nodeGrid[r])):
                bottomRight = nodeGrid[r][n]
                edgeDist = bottomRight[0] - bottomLeft[0]
                topLeft = (bottomLeft[0], bottomLeft[1]+edgeDist)
                topRight = (bottomRight[0], bottomRight[1]+edgeDist)
                if topLeft in allNodes and topRight in allNodes:
                    ans += 1
    return ans

    
def solution2_v1():
    inpt = getInput()

    allNodes = set()
    # Dict where key = int for each node x coordinate, and value = list of nodes with that x coord, sorted in ascending y coords
    nodeXcoords = {}
    # Set (which will turn into a list) for each valid x coordinate in ascending order
    xValues = set()

    for y in range(len(inpt)):
        for x in range(len(inpt[y])):
            if inpt[y][x] == '#':
                node = (x,y)
                allNodes.add(node)
                nodeXcoords.setdefault(x, []).append(node)
                xValues.add(x)

    # Sorting all x values in ascending order
    xValues = list(xValues)
    xValues.sort()

    ans = 0

    # Looping through every node based on their x coord, and then checking all x coords greater than that
    for i in range(len(xValues)):
        x = xValues[i]
        #for node in nodeXcoords[x]:


    return ans


def solution2():
    inpt = getInput()

    allNodes = set()

    for y in range(len(inpt)):
        for x in range(len(inpt[y])):
            if inpt[y][x] == '#':
                node = (x,y)
                allNodes.add(node)

    ans = 0
    
    # I know this is a very lazy and inefficient solution for execution, but it's a lot simpler to write
    # than the more efficient solution I was brainstorming before.
    for bottomLeft in allNodes:
        # Fast coding method to get all nodes with a greater x coord than the current bottom-left node
        # to act as the bottom-right corner of a square
        allBRnodes = [_ for _ in allNodes if (_[0] > bottomLeft[0] and _[1] >= bottomLeft[1])]
        for bottomRight in allBRnodes:
            # Using the x,y offsets for these corners to determine where the coords for the top-left and
            # top-right nodes should exist. This covers unrotated squares and all squares rotated up to
            # (but not including) 90 degrees
            xOffset = bottomRight[0] - bottomLeft[0]
            yOffset = bottomRight[1] - bottomLeft[1]
            topLeft = (bottomLeft[0]-yOffset, bottomLeft[1]+xOffset)
            topRight = (bottomRight[0]-yOffset, bottomRight[1]+xOffset)

            if topLeft in allNodes and topRight in allNodes:
                ans += 1

    return ans

print("Year " + aocDate[0] + " Day " + aocDate[1] + " solution part 1:", solution1())
print("Year " + aocDate[0] + " Day " + aocDate[1] + " solution part 2:", solution2())