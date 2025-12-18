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


def solution2():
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
    vEdges[vertical[]] #NOTE: brain is fried and might have screwed up the horizontal and vertical adjacent edges here

    


#print("Year " + aocDate[0] + " Day " + aocDate[1] + " solution part 1:", solution1())
print("Year " + aocDate[0] + " Day " + aocDate[1] + " solution part 2:", solution2())
""" Misc data for part 2:
        X ranges from 2012 - 98303
        Y ranges from 1772 - 98321
        Tile closest to origin point: (17905, 13041)
        Tiles connected to origin point: [(17905, 14055), (18645, 13041)]
        There are no 2 connected edges that are along the same axis. All tiles represent a 90 degree angle
        Every tile has exactly 2 connected edges, so they don't directly circle back on themselves
"""