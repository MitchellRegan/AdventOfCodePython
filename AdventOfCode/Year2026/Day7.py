aocDate = [__file__.split('/')[-2][4:], __file__.split('/')[-1][3:-3]]
inFile = ""
testing = 0
if testing:
    inFile = '/'.join(__file__.split('/')[:-1]) + "/InputTestFiles/d" + aocDate[1] + "_test.txt"
else:
    inFile = '/'.join(__file__.split('/')[:-1]) + "/InputRealFiles/d" + aocDate[1] + "_real.txt"


def getInput():
    # Set containing all unique point IDs
    allPoints = set()
    # Dict where key = string for the name of the point, value = (x, y) coords for where the point is
    positions = {}
    # Dict where key = string for point ID, value = (other point, x offset, y offset)
    offsets = {}
    # Dict where key = string for the name of the point, value = (point 1, point 2) for which points it's located between
    midpoints = {}

    with open(inFile, 'r') as f:
        for line in f:
            line = line.strip().split(' ')
            pointID = line[0]
            allPoints.add(pointID)

            if line[2] == 'at':
                x, y = line[-1].split(',')
                positions[pointID] = (int(x), int(y))
            elif line[2] == "between":
                midpoints[pointID] = (line[3], line[5])
                allPoints.add(line[3])
                allPoints.add(line[5])
            else:
                point2 = line[-1]
                x, y = line[2].split(',')
                x = (int(x) if x[0] == '-' else int(x[1:]))
                y = (int(y) if y[0] == '-' else int(y[1:]))
                offsets[pointID] = (point2, x, y)
                allPoints.add(point2)
    
    return allPoints, positions, offsets, midpoints
            

def solution1():
    allPoints, positions, offsets, midpoints = getInput()

    if testing:
        print(f"All Points: {','.join(allPoints)}")
        print("Known Positions:")
        for k in positions.keys():
            print(f"\t{k}: {positions[k]}")
        print("Offsets:")
        for k in offsets.keys():
            print(f"\t{k}: {offsets[k]}")
        print("Midpoints:")
        for k in midpoints.keys():
            print(f"\t{k}: {midpoints[k]}")

    def getPointPos(pointID:str)->tuple:
        """Recursive function to get the (x,y) positions of the given point."""
        # If already found, just returning the value
        if pointID in positions:
            return positions[pointID]
        # If in the offsets dict, getting the position based on the other point it's offset from
        elif pointID in offsets:
            otherPoint, xOffset, yOffset = offsets[pointID]
            otherX, otherY = getPointPos(otherPoint)
            positions[pointID] = (otherX + xOffset, otherY + yOffset)
            return positions[pointID]
        # If in the midpoints dict, get the other 2 points and this one is at their midpoint
        elif pointID in midpoints:
            point1, point2 = midpoints[pointID]
            x1, y1 = getPointPos(point1)
            x2, y2 = getPointPos(point2)
            positions[pointID] = ((x2+x1)//2, (y2+y1)//2)
            return positions[pointID]

        # Otherwise something went wrong...
        print("ERROR: Point with ID", pointID, "not a valid point!")
        return (-1,-1)


    # The answer is the comma-separated x,y for where the SHOVEL point is
    shovelPos = getPointPos("SHOVEL")
    return f"{shovelPos[0]},{shovelPos[1]}"

    
def solution2():
    allPoints, positions, offsets, midpoints = getInput()

    allPoints = [f"{_:8s}" for _ in allPoints]
    allPoints.sort()
    prtStr = ''
    for i in range(len(allPoints)):
        if i % 20 == 0:
            print(prtStr)
            prtStr = ''
        prtStr += allPoints[i] + '  '
    print(prtStr)
    

    # Set containing all points that have invalid instructions
    invalidPoints = set()

    def getPointPos(pointID:str)->tuple:
        """Recursive function to get the (x,y) positions of the given point."""
        # If already found, just returning the value
        if pointID in positions:
            return positions[pointID]
        # If in the offsets dict, getting the position based on the other point it's offset from
        elif pointID in offsets:
            otherPoint, xOffset, yOffset = offsets[pointID]
            otherX, otherY = getPointPos(otherPoint)
            # If the other point is valid, this one is valid too
            if otherPoint not in invalidPoints:
                positions[pointID] = (otherX + xOffset, otherY + yOffset)
                return positions[pointID]
        # If in the midpoints dict, get the other 2 points and this one is at their midpoint
        elif pointID in midpoints:
            point1, point2 = midpoints[pointID]
            x1, y1 = getPointPos(point1)
            x2, y2 = getPointPos(point2)
            #If both of the other points are valid, this one is considered valid too
            if point1 not in invalidPoints or point2 not in invalidPoints:
                positions[pointID] = ((x2+x1)//2, (y2+y1)//2)
                return positions[pointID]

        # Otherwise this point has invalid instructions and is disregarded from future use
        invalidPoints.add(pointID)
        return (-1,-1)

    # Finding the positions of every valid point
    for p in allPoints:
        getPointPos(p)

    # Making a grid of all valid points and printing them out to look for the big X
    minMaxX = [float("inf"), -1*float("inf")]
    minMaxY = [float("inf"), -1*float("inf")]
    for p in positions.keys():
        minMaxX[0] = min(minMaxX[0], positions[p][0])
        minMaxX[1] = max(minMaxX[1], positions[p][0])
        minMaxY[0] = min(minMaxY[0], positions[p][1])
        minMaxY[1] = max(minMaxY[1], positions[p][1])

    bigX = [p for p in positions.keys() if positions[p][0] == minMaxX[1]][0]
    print("Points with biggest X values:", bigX)
    print(f"{positions[bigX][0]},{positions[bigX][1]}")

    # Making divisors to make each position fit within a grid
    if False:
        xDiff = minMaxX[1] - minMaxX[0]
        yDiff = minMaxY[1] - minMaxY[0]
        gridSize = 200
        print(f"\tX from {minMaxX[0]} to {minMaxX[1]}, Difference: {xDiff}")
        print(f"\tY from {minMaxY[0]} to {minMaxY[1]}, Difference: {yDiff}")

        grid = []
        for r in range(gridSize+1):
            row = [' ']*(gridSize+1)
            grid.append(row)
        
        for p in positions.keys():
            col = ((positions[p][0] - minMaxX[0]) / xDiff) * gridSize
            row = ((positions[p][1] - minMaxY[0]) / yDiff) * gridSize
            #print(f"Point {p}, pos {positions[p]}, col {col}, row {row}")
            grid[int(row)][int(col)] = '#'

        for row in grid:
            print(''.join(row))

    """
        X from 3593 to 19386, Difference: 15793
        Y from 2637 to 20615, Difference: 17978
        Answer is NOT the coordinate of the position with the largest X coord
    """
    return


print("Year " + aocDate[0] + " Day " + aocDate[1] + " solution part 1:", solution1())
print("Year " + aocDate[0] + " Day " + aocDate[1] + " solution part 2:", solution2())