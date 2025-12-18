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

    for i in range(len(inpt)):
        inpt[i] = [int(x) for x in inpt[i]]
        tensVal = max(inpt[i])
        tensIndex = inpt[i].index(tensVal)

        bestVal = 0
        if tensIndex == 0:
            bestVal = (tensVal * 10) + max(inpt[i][1:])
        elif tensIndex == len(inpt[i])-1:
            bestVal = (max(inpt[i][:-1]) * 10) + tensVal
        else:
            prev = (max(inpt[i][:tensIndex]) * 10) + tensVal
            next = (tensVal * 10) + max(inpt[i][tensIndex+1:])
            bestVal = max(prev,next)

        ans += bestVal

    return ans


def largest_12_jolt(row:list, remainingDigits:int=12, indexList:list=[])->int:
    """
    Recursively finds the largest 12-digit-long int in a list of ints.
    
    :param list row: List of integer values.
    :param int remainingDigits: The remaining number of digit values to find in row.
    :param indexList: List of index values for digits already found.
    :returns int: 12-digit-long integer found.
    """
    #Recursion breaker, turning each int into a digit in the combined value
    if remainingDigits == 0:
        ans = 0
        for i in range(12):
            ans += 10**(11-i) * row[indexList[i]]
        return ans
    
    rangeLeftIndex = 0
    rangeRightIndex = len(row) - remainingDigits + 1

    #If this is the first recursion, we start from index 0
    if remainingDigits == 12:
        rangeLeftIndex = 0
    #If this isn't the first recursion, we go off of the most recent index found
    else:
        rangeLeftIndex = indexList[-1]+1

    #Getting the smaller list of valid ints that can be used for the next digit
    subRow = row[rangeLeftIndex:rangeRightIndex]
    maxVal = max(subRow)
    positions = [i for i,x in enumerate(subRow) if x == maxVal]
    bestJolt = 0
    #Multiple indexes for highest-value digits are possible, so we test a recursion using each one
    for index in positions:
        newIndexList = [x for x in indexList]
        if len(indexList) > 0:
            newIndexList.append(index + indexList[-1]+1)
        else:
            newIndexList.append(index)
        bestJolt = max(bestJolt, largest_12_jolt(row, remainingDigits-1, newIndexList))
    return bestJolt


def solution2():
    inpt = getInput()
    ans = 0

    for i in range(len(inpt)):
        row = [int(x) for x in inpt[i]]
        bestJoltage = largest_12_jolt(row)
        testing and print("Row:", row, "  Best:", bestJoltage)
        ans += bestJoltage

    return ans


print("Year " + aocDate[0] + " Day " + aocDate[1] + " solution part 1:", solution1())
print("Year " + aocDate[0] + " Day " + aocDate[1] + " solution part 2:", solution2())