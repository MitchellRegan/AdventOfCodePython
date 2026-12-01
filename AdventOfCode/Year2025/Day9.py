# NOTE: Had to change the splits from '\\' to '/' due to changing environment to Linux
aocDate = [__file__.split('/')[-2][4:], __file__.split('/')[-1][3:-3]]
inFile = ""
testing = 1
if testing:
    inFile = '/'.join(__file__.split('/')[:-1]) + "/InputTestFiles/d" + aocDate[1] + "_test.txt"
else:
    inFile = '/'.join(__file__.split('/')[:-1]) + "/InputRealFiles/d" + aocDate[1] + "_real.txt"


def getInput():
    inpt = []

    with open(inFile, 'r') as f:
        for line in f:
            if line[-1] == '\n':
                line = line[:-1]
            line = tuple([int(x) for x in line.split(',')])
            inpt.append(line)
    
    return inpt
            

def solution1():
    inpt = getInput()
    numTiles = len(inpt)
    ans = 0

    for i in range(0, numTiles-1):
        for j in range(i+1, numTiles):
            x1,y1 = inpt[i]
            x2,y2 = inpt[j]
            area = (max(x1,x2)-min(x1,x2)+1) * (max(y1,y2)-min(y1,y2)+1)
            ans = max(ans, area)

    return ans


def solution2_v1():
    inpt = getInput()
    numTiles = len(inpt)
    ans = 0

    #Dict for easy reference of which tiles are connected to which other tiles
    tileEdgeConnections = {} #key: tile (x,y) coord, value: List [(x,y),(x,y)] of the 2 connected tiles

    #Tracking the individual locations of each vertical and horizontal edge
    vEdges = {} #key: x-coord, value: list of lists [min-Y, max-Y, direction char] y-coord range that the edge is at and its inward direction
    hEdges = {} #key: y-coord, value: list of lists [min-X, max-X, direction char] x-coord range that the edge is at and its inward direction

    #Tile closest to (0,0) to act as our origin point for BFS later
    originTile = [(x+y,x,y) for (x,y) in inpt]
    originTile.sort(key=lambda x:x[0])
    originTile = (originTile[0][1], originTile[0][2])
    print("origin tile:", originTile)
    originIndex = inpt.index(originTile)
    print("Origin tile at index", originIndex)
    i = originIndex
    j = i+1



    for i in range(numTiles):
        #Getting the endpoint tiles for each edge
        x1,y1 = inpt[i]
        x2 = y2 = 0
        if i+1 < numTiles:
            x2,y2 = inpt[i+1]
        else:
            x2,y2 = inpt[0]

        #Tracking all tile edge connections
        tileEdgeConnections.setdefault((x1,y1), []).append((x2,y2))
        tileEdgeConnections.setdefault((x2,y2), []).append((x1,y1))

        #If edge is vertical
        if x1 == x2:
            vEdges.setdefault(x1, []).append([min(y1,y2), max(y1,y2), '?'])
        #If edge is horizontal
        else:
            hEdges.setdefault(y1, []).append([min(x1,x2), max(x1,x2), '?'])

    #All x-coords of each vertical edge, sorted from smallest to largest for binary search
    vEdgeCoords = [x for x in vEdges.keys()]
    vEdgeCoords.sort()
    #All y-coords of each horizontal edge, sorted from smallest to largest for binary search
    hEdgeCoords = [y for y in hEdges.keys()]
    hEdgeCoords.sort()

    #Make list of vertical x-coords and list of vertical y-coords
    #Sort both lists from small-large
    #When iterating each corner for determinging area, check for any vertical or horizontal edges that are between the corners' coords
    #Use a binary-search on the 2 lists of coords to quickly find all that fall within the checked rectangle's bounds
    

    return ans


def solution2_v2():
    inpt = getInput()
    numTiles = len(inpt)
    ans = 0

    """
    Find the tile closest to coordinate (0,0). This tile will be our origin point
    From the origin point, make a list of tiles to its diagonals that don't fall on any edges
        I.e. (x-1,y-1), (x+1,y+1), (x-1,y+1), (x+1,y-1)
    Iterate through each and use them as starting points for a BFS
        If any tile in the BFS queue goes out of bounds, then we skip it and go to check the next diagonal.
            This is because that starting tile is outside the area outlined by all the edges
            By starting close to (0,0) we can quickly determine which part is out of bounds using early-exit
        NOTE: If we limit the range of the BFS to be the Manhattan distance from the origin point to (-1,-1)
            we can quickly eliminate all of the diagonal starting points that are outside the outlined area
    Once we know exactly which of the starting diagonals are in-bounds, we can use them to designate the "inward"
        direction of the edges it touches.
    Then by knowing the first 2 inward edges, we can iterate through connected edges to determine their inward
        directions as well until all are known.
    """

    #Dict for easy reference of which tiles are connected to which other tiles
    tileEdgeConnections = {} #key: tile (x,y) coord, value: List [(x,y),(x,y)] of the 2 connected tiles

    #Tracking the individual locations of each vertical and horizontal edge
    vEdges = {} #key: x-coord, value: list of lists [min-Y, max-Y, direction char] y-coord range that the edge is at and its inward direction
    hEdges = {} #key: y-coord, value: list of lists [min-X, max-X, direction char] x-coord range that the edge is at and its inward direction
    

    #Tile closest to (0,0) since we know that the diagonal (x+1,y+1) from this point will have to be on the interior of the shape being created
    originTile = [(x+y,x,y) for (x,y) in inpt]
    originTile.sort(key=lambda x:x[0])
    originTile = (originTile[0][1], originTile[0][2])
    print("origin tile:", originTile)
    originIndex = inpt.index(originTile)
    print("Origin tile at index", originIndex)

    #Identifying the first 2 edges in the border that are adjacent to our origin tile
    horizontal = inpt[originIndex-1]
    vertical = inpt[originIndex+1]
    if horizontal[0] != originTile[0]:
        placeholder = horizontal
        horizontal = vertical
        vertical = placeholder
    
    #Defining the interior-pointing direction for these border edges
    #vEdges[vertical[]] #NOTE: brain is fried and might have screwed up the horizontal and vertical adjacent edges here


class CornerPoint():
    """Struct to hold the X,Y coordinate of a point as well as the direction that points toward the interior of the
    enclosed shape formed by the lines between all corner points."""

    def __init__(self, xCoord:int, yCoord:int):
        """
        :param int xCoord: The point's X-coordinate.
        :param int yCoord: The point's Y-coordinate.
        """
        self.x = xCoord
        self.y = yCoord
        self.xDir = ''
        """'': Undefined, 'L': Interior is to the left, 'R': Interior is to the right."""
        self.yDir = ''
        """'': Undefined, 'U': Interior is above, 'D': Interior is below."""

    def __str__(self):
        return f"({self.x}, {self.y}) Dir: {self.xDir}{self.yDir}"

    
def solution2():
    """    
    Strategy:
        - When getting the list of each coordinate, replace the [x:int, y:int] list with [x:int, y:int, xdir:int, ydir:int]
            - These extra variables will be used to point toward the interior area of the shape formed
                by each corner point, acting kind of like the opposite of a normal angle.
            - xdir of 1 means that the interior area is to the RIGHT of this point, and xdir of -1 is to the LEFT.
            - ydir of 1 means the interior area is ABOVE this point, and ydir of -1 is BELOW.
            - Initialize the xdir and ydir values to 0 to denote that they still need to be determined.
        - Code finds min/max X and min/max Y.
        - Find one point where either the x or y coords are on one of these min/max bounds.
        - Since it's at the limit of the graph, we know that the interior part of the shape must be
            pointing toward the center of the shape.
            - e.g. if this point is (0,0) and the min/max Y range is 0-10, the interior area of the
                shape must be above this point (ydir=1).
        - After finding the first direction for this point, find the other direction by making it point
            toward the next point in the list.
            - e.g. This point is (0,0), ydir=1, and the next point is (2,0). We know that the interior must
                exist between x=0 and x=2, so it's to the right (xdir=1).
        - Once we find a single point where we can determine both the xdir and ydir, we can traverse the list of
            points in-order, using the prior point's xdir and ydir, until all point directions are found.
            - If the current point and prior point have the same x coord, they'll have the same ydir, and
                the xdir will point toward the next point's x coord.
            - If the current point and prior point have the same y coord, they'll have the same xdir, and
                the ydir will point toward the next point's y coord.
    """
    # Replacing the [x:int, y:int] input list with [x:int, y:int, xdir:str, ydir:str]
    #   These extra variables will be used to point toward the interior area of the shape formed
    #   by each corner point, acting kind of like the opposite of a normal angle.
    #       xdir of R means that the interior area is to the RIGHT of this point, and xdir of L is to the LEFT.
    #       ydir of U means the interior area is ABOVE this point, and ydir of D is BELOW.
    #       The xdir and ydir values initialized to '' to denote that they still need to be determined.
    inpt = [CornerPoint(x[0], x[1]) for x in getInput()]
    numPoints = len(inpt)

    # Finding index of one point where either the x or y coords are on one of these min/max bounds.
    #   Since it's at the limit of the graph, we know that the interior part of the shape must be
    #   pointing toward the center of the shape.
    #       e.g. if this point is (0,0) and the min/max Y range is 0-10, the interior area of the
    #       shape must be above this point (ydir=1).
    currIndex = -1
    minX = float('inf')
    for i in range(numPoints):
        if inpt[i].x < minX:
            minX = inpt[i].x
            currIndex = i
    inpt[currIndex].xDir = 'R'
    testing and print("Starting Point:", inpt[currIndex], "at index", currIndex)

    # After finding the first direction for this point, find the other direction by making it point
    #   toward the next point in the list.
    #       e.g. This point is (0,0), ydir=1, and the next point is (2,0). We know that the interior must
    #       exist between x=0 and x=2, so it's to the right (xdir=1).
    nextIndex = (currIndex+1) % numPoints
    inpt[currIndex].yDir = ('U' if inpt[nextIndex].y > inpt[currIndex].y else 'D')

    # Once we find a single point where we can determine both the xdir and ydir, we can traverse the list of
    # points in-order to find the next point's xdir and ydir until all point directions are found.
    while inpt[nextIndex].xDir == '' or inpt[nextIndex].yDir == '':
        print("\tCurrent Point:", inpt[currIndex], "at index", currIndex)
        #print("\tNext Point:   ", inpt[nextIndex], "at index", nextIndex)

        # If the current point and next point have the same x coord, they'll have the same xdir, and
        # the ydir will point toward the current point's y coord.
        if inpt[currIndex].x == inpt[nextIndex].x:
            inpt[nextIndex].xDir = inpt[currIndex].xDir
            inpt[nextIndex].yDir = ('U' if inpt[nextIndex].y < inpt[currIndex].y else 'D')
        # If the current point and next point have the same y coord, they'll have the same ydir, and
        # the xdir will point toward the current point's x coord.
        elif inpt[currIndex].y == inpt[nextIndex].y:
            inpt[nextIndex].yDir = inpt[currIndex].yDir
            inpt[nextIndex].xDir = ('L' if inpt[nextIndex].x > inpt[currIndex].x else 'R')

        currIndex = nextIndex
        nextIndex = (nextIndex+1) % numPoints

    if testing:
        grid = []
        maxX = max([_.x for _ in inpt])+1
        maxY = max([_.y for _ in inpt])+1
        for r in range(maxY):
            newRow = ['_']*maxX
            grid.append(newRow)

        for i in range(numPoints):
            _ = inpt[i]
            xOffset = (1 if _.xDir == 'R' else -1)
            yOffset = (1 if _.yDir == 'U' else -1)
            grid[_.y+yOffset][_.x+xOffset] = 'X'
            grid[_.y][_.x] = str(i)
        for row in grid:
            print(''.join(row))


#print("Year " + aocDate[0] + " Day " + aocDate[1] + " solution part 1:", solution1())
print("Year " + aocDate[0] + " Day " + aocDate[1] + " solution part 2:", solution2())
""" Misc data for part 2:
        X ranges from 2012 - 98303
        Y ranges from 1772 - 98321
        Tile closest to origin point: (17905, 13041)
        Tiles connected to origin point: [(17905, 14055), (18645, 13041)]
        There are no 2 connected edges that are along the same axis. All tiles represent a 90 degree angle
        Every tile has exactly 2 connected edges, so they don't directly circle back on themselves

    Strategy:
        - When getting the list of each coordinate, replace the [x:int, y:int] list with [x:int, y:int, xdir:int, ydir:int]
            - These extra variables will be used to point toward the interior area of the shape formed
                by each corner point, acting kind of like the opposite of a normal angle.
            - xdir of 1 means that the interior area is to the RIGHT of this point, and xdir of -1 is to the LEFT.
            - ydir of 1 means the interior area is ABOVE this point, and ydir of -1 is BELOW.
            - Initialize the xdir and ydir values to 0 to denote that they still need to be determined.
        - Code finds min/max X and min/max Y.
        - Find one point where either the x or y coords are on one of these min/max bounds.
        - Since it's at the limit of the graph, we know that the interior part of the shape must be
            pointing toward the center of the shape.
            - e.g. if this point is (0,0) and the min/max Y range is 0-10, the interior area of the
                shape must be above this point (ydir=1).
        - After finding the first direction for this point, find the other direction by making it point
            toward the next point in the list.
            - e.g. This point is (0,0), ydir=1, and the next point is (2,0). We know that the interior must
                exist between x=0 and x=2, so it's to the right (xdir=1).
        - Once we find a single point where we can determine both the xdir and ydir, we can traverse the list of
            points in-order, using the prior point's xdir and ydir, until all point directions are found.
            - If the current point and prior point have the same x coord, they'll have the same ydir, and
                the xdir will point toward the next point's x coord.
            - If the current point and prior point have the same y coord, they'll have the same xdir, and
                the ydir will point toward the next point's y coord.
"""