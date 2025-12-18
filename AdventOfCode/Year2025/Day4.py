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
    ans = 0
    rollPositions = set()

    for row in range(len(inpt)):
        for col in range(len(inpt[0])):
            if inpt[row][col] == '@':
                rollPositions.add((row,col))

    for pos in rollPositions:
        r,c = pos
        count = 0
        for adj in [(r-1,c-1),(r-1,c),(r-1,c+1),(r,c-1),(r,c+1),(r+1,c-1),(r+1,c),(r+1,c+1)]:
            if adj in rollPositions:
                count += 1
        if count < 4:
            ans += 1

    return ans


def solution2():
    inpt = getInput()
    ans = 0

    #Getting a set of all unique (row,col) positions of rolls
    rollPositions = set()
    for row in range(len(inpt)):
        for col in range(len(inpt[0])):
            if inpt[row][col] == '@':
                rollPositions.add((row,col))

    #Looping and removing rolls until we hit an iteration where no rolls were removed
    while True:
        removedPos = set()
        for pos in rollPositions:
            r,c = pos
            count = 0
            for adj in [(r-1,c-1),(r-1,c),(r-1,c+1),(r,c-1),(r,c+1),(r+1,c-1),(r+1,c),(r+1,c+1)]:
                if adj in rollPositions:
                    count += 1
            if count < 4:
                ans += 1
                removedPos.add(pos)

        #If no rolls were removed this iteration, we're done
        if len(removedPos) == 0:
            break
        else:
            for pos in removedPos:
                rollPositions.remove(pos)

    return ans


print("Year " + aocDate[0] + " Day " + aocDate[1] + " solution part 1:", solution1())
print("Year " + aocDate[0] + " Day " + aocDate[1] + " solution part 2:", solution2())