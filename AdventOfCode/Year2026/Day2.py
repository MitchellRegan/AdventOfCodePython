aocDate = [__file__.split('/')[-2][4:], __file__.split('/')[-1][3:-3]]
inFile = ""
testing = 0
if testing:
    inFile = '/'.join(__file__.split('/')[:-1]) + "/InputTestFiles/d" + aocDate[1] + "_test.txt"
else:
    inFile = '/'.join(__file__.split('/')[:-1]) + "/InputRealFiles/d" + aocDate[1] + "_real.txt"


def getInput():
    inpt = ''

    with open(inFile, 'r') as f:
        for line in f:
            inpt = line.lstrip()
    
    return inpt
            

def solution1():
    inptPath = getInput()

    colorIndexes = {'r':0, 'o':1, 'y':2, 'g':3, 'b':4, 'v':5}
    prevColor = 'r' # Instructions say that you have to start at red
    prevColorIndex = 0

    # If the first letter in the input path is r, the following loop will start by adding 6,
    # so we offset that here.
    dist = 0
    
    for color in inptPath:
        colorIndex = colorIndexes[color]

        # Same color requires a full loop of all 6 colors
        if color == prevColor:
            dist += 6
        # Color with a higher index value
        elif prevColorIndex < colorIndex:
            dist += colorIndex - prevColorIndex
        # Color with a lower index value
        else:
            dist += 6 - prevColorIndex + colorIndex
        
        prevColor = color
        prevColorIndex = colorIndex
    
    return dist

    
def solution2():
    inptPath = getInput()

    # Sorting the input path so that all color values are grouped together. Tt starts with all
    # 'r' values, then goes in descending order of color.
    newPath = ''
    for c in "rvbgyo":
        colorGroup = [c] * inptPath.count(c)
        newPath += ''.join(colorGroup)

    # The rest is the same code as part 1, just using newPath in the for loop.
    colorIndexes:dict = {'r':0, 'o':1, 'y':2, 'g':3, 'b':4, 'v':5}
    prevColor = 'r' # Instructions say that you have to start at red
    prevColorIndex = 0
    dist = 0
    
    for color in newPath:
        colorIndex = colorIndexes[color]

        # Same color requires a full loop of all 6 colors
        if color == prevColor:
            dist += 6
        # Color with a higher index value
        elif prevColorIndex < colorIndex:
            dist += colorIndex - prevColorIndex
        # Color with a lower index value
        else:
            dist += 6 - prevColorIndex + colorIndex
        
        prevColor = color
        prevColorIndex = colorIndex
    
    return dist


print("Year " + aocDate[0] + " Day " + aocDate[1] + " solution part 1:", solution1())
print("Year " + aocDate[0] + " Day " + aocDate[1] + " solution part 2:", solution2())