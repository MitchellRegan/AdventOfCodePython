# NOTE: Had to change the splits from '\\' to '/' due to changing environment to Linux
aocDate = [__file__.split('/')[-2][4:], __file__.split('/')[-1][3:-3]]
inFile = ""
testing = 1
if testing:
    inFile = '/'.join(__file__.split('/')[:-1]) + "/InputTestFiles/d" + aocDate[1] + "_test.txt"
else:
    inFile = '/'.join(__file__.split('/')[:-1]) + "/InputRealFiles/d" + aocDate[1] + "_real.txt"


def getInput():
    shapes = []
    regions = []
    onShapes = True

    with open(inFile, 'r') as f:
        currShape = []
        currRegion = []
        for line in f:
            if line[-1] == '\n':
                line = line[:-1]

            if onShapes and 'x' in line:
                onShapes = False

            if onShapes:
                if line == '':
                    shapes.append(currShape)
                    currShape = []
                elif line[-1] != ':':
                    currShape.append(line)
            else:
                line = line.split(': ')
                size = [int(x) for x in line[0].split("x")]
                nums = [int(x) for x in line[1].split(' ')]
                regions.append((size, nums))
    
    return shapes, regions
            

def rotateShape90counterclockwise(shape:list)->list:
    """Rotates a 2D list counter-clockwise. Reference used: https://stackoverflow.com/questions/8421337/rotating-a-two-dimensional-array-in-python"""
    rotated = list(zip(*shape))[::-1]
    for i in range(len(rotated)):
        rotated[i] = ''.join(rotated[i])
    return rotated


def rotateShape90clockwise(shape:list)->list:
    """Rotates a 2D list clockwise. Reference used: https://stackoverflow.com/questions/8421337/rotating-a-two-dimensional-array-in-python"""
    rotated = list(zip(*shape[::-1]))
    for i in range(len(rotated)):
        rotated[i] = ''.join(rotated[i])
    return rotated


def flipShape(shape:list)->list:
    """Mirrors the given shape across the Y-axis."""
    flipped = [x[::-1] for x in shape]
    return flipped


def solution1():
    shapes, regions = getInput()
    ans = 0

    for r in regions:
        #Width x length of the available rectangle to work within
        width,length = r[0]
        #Getting all available shapes
        availableGifts = []
        print("Available Shapes:")
        for i in range(len(r[1])):
            for x in range(r[1][i]):
                availableGifts.append(shapes[i])
                print("\t", shapes[i])

        s = [x for x in shapes[0]]
        print("Starting shape:")
        for line in s:
            print(line)
        s = rotateShape90clockwise(s)
        print("Rotating shape 90 degrees clockwise:")
        for line in s:
            print(line)
        s = rotateShape90counterclockwise(s)
        print("Rotating shape 90 degrees counter-clockwise:")
        for line in s:
            print(line)
        s = flipShape(s)
        print("Flipping shape across y-axis:")
        for line in s:
            print(line)
        break

    return ans


def solution2():
    inpt = getInput()
    ans = 0



    return ans


print("Year " + aocDate[0] + " Day " + aocDate[1] + " solution part 1:", solution1())
print("Year " + aocDate[0] + " Day " + aocDate[1] + " solution part 2:", solution2())