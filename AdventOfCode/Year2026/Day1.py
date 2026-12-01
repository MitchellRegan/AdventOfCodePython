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
            inpt.append(int(line))
    
    return inpt
            

def solution1():
    inpt = getInput()
    idNums = {}

    for num in inpt:
        idNums.setdefault(num, 0)
        idNums[num] += 1

    bestNums = [_ for _ in idNums.keys()]
    bestNums.sort(reverse=True, key=lambda x: idNums[x])
    
    return bestNums[0] * bestNums[1] * bestNums[2]

    
def solution2():
    inpt = getInput()
    idNums = {}

    for num in inpt:
        idNums.setdefault(num, 0)
        idNums[num] += 1

    bestNums = [_ for _ in idNums.keys()]
    bestNums.sort(key=lambda x: idNums[x])
    
    return bestNums[0] * bestNums[1] * bestNums[2]


print("Year " + aocDate[0] + " Day " + aocDate[1] + " solution part 1:", solution1())
print("Year " + aocDate[0] + " Day " + aocDate[1] + " solution part 2:", solution2())