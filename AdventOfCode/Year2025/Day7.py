# NOTE: Had to change the splits from '\\' to '/' due to changing environment to Linux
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
            if line[-1] == '\n':
                line = line[:-1]
            inpt.append(line)
    
    return inpt
            

def solution1():
    inpt = getInput()
    rows = len(inpt)
    cols = len(inpt[0])
    ans = 0

    #Finding the starting position of the beam and all splitter locations
    startPos = (1, inpt[0].index('S'))
    splitPos = set()
    for r in range(1, rows):
        for c in range(cols):
            if inpt[r][c] == '^':
                splitPos.add((r,c))

    #Iterating each row at a time to make beams travel downward
    beams = set()
    beams.add(startPos)
    for row in range(1, rows):
        #Set to contain locations where beams will be in the next row down
        nextBeams = set()
        for b in beams:
            r,c = b
            downBeam = (r+1,c)
            #If a splitter is hit, the 2 beams appear in the next row to the left and right of the splitter
            if downBeam in splitPos:
                ans += 1
                nextBeams.add((r+1,c-1))
                nextBeams.add((r+1,c+1))
            #If no splitter is hit, this down beam keeps on going
            else:
                nextBeams.add(downBeam)

        beams = nextBeams

    return ans


def solution2():
    inpt = getInput()
    rows = len(inpt)
    cols = len(inpt[0])
    ans = 0

    #Finding the starting position of the beam and all splitter locations
    startPos = (1, inpt[0].index('S'))
    splitPos = set()
    for r in range(1, rows):
        for c in range(cols):
            if inpt[r][c] == '^':
                splitPos.add((r,c))

    #Iterating each row at a time to make beams travel downward
    beams = set()
    beams.add(startPos)
    timelines = {startPos:1}
    for row in range(1, rows):
        #Set to contain locations where beams will be in the next row down
        nextBeams = set()
        for b in beams:
            r,c = b
            downBeam = (r+1,c)
            #If a splitter is hit, the 2 beams appear in the next row to the left and right of the splitter
            if downBeam in splitPos:
                left = (r+1,c-1)
                right = (r+1,c+1)
                #Adding each beam split to the set to track for next row down
                nextBeams.add(left)
                nextBeams.add(right)
                #Storing the number of timelines each beam split is currently in
                timelines.setdefault(left, 0)
                timelines[left] += timelines[b]
                timelines.setdefault(right, 0)
                timelines[right] += timelines[b]
            #If no splitter is hit, this down beam keeps on going
            else:
                nextBeams.add(downBeam)
                timelines.setdefault(downBeam, 0)
                timelines[downBeam] += timelines[b]

        beams = nextBeams

    #After we make it to the last row, we count up all of the concurrent timelines
    for endBeam in nextBeams:
        ans += timelines[endBeam]

    return ans


print("Year " + aocDate[0] + " Day " + aocDate[1] + " solution part 1:", solution1())
print("Year " + aocDate[0] + " Day " + aocDate[1] + " solution part 2:", solution2())