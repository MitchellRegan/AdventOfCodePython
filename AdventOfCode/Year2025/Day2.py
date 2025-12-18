# NOTE: Had to change the splits from '\\' to '/' due to changing environment to Linux
aocDate = [__file__.split('/')[-2][4:], __file__.split('/')[-1][3:-3]]
inFile = ""
testing = 1
if testing:
    inFile = '/'.join(__file__.split('/')[:-1]) + "/InputTestFiles/d" + aocDate[1] + "_test.txt"
else:
    inFile = '/'.join(__file__.split('/')[:-1]) + "/InputRealFiles/d" + aocDate[1] + "_real.txt"


def getInput():
    instructions = []

    with open(inFile, 'r') as f:
        for line in f:
            if line[-1] == '\n':
                line = line[:-1]
            instructions = line.split(',')
    
    return instructions
            

def solution1():
    ids = getInput()
    ans = 0

    for id in ids:
        id1,id2 = id.split('-')
        minRange = int(id1)
        maxRange = int(id2)

        #If both values are odd, they can't evenly be cut in half so there's nothing to check
        if len(id1) % 2 == 1 and len(id2) % 2 == 1:
            continue
        #If both values have uneven number of digits, we make sure both are even-numbered to cut in half
        elif len(id1) != len(id2):
            if len(id1) % 2 == 1:
                id1 = '0' + id1
            else:
                id2 = id2 + '0'

        id1 = id1[:len(id1)//2]
        id2 = id2[:len(id2)//2]

        for i in range(int(id1), int(id2)+1):
            checkVal = int(str(i) + str(i))
            if minRange <= checkVal and checkVal <= maxRange:
                ans += checkVal

    return ans


def solution2():
    ids = getInput()
    ans = 0

    for id in ids:
        id1,id2 = id.split('-')
        minRange = int(id1)
        maxRange = int(id2)

        #If both values have uneven number of digits, we make sure both are even-numbered to cut in half
        if len(id1) != len(id2):
            if len(id1) % 2 == 1:
                id1 = '0' + id1
            else:
                id2 = id2 + '0'

        id1 = id1[:len(id1)//2]
        id2 = id2[:len(id2)//2]

        for i in range(int(id1), int(id2)+1):
            checkVal = int(str(i) + str(i))
            if minRange <= checkVal and checkVal <= maxRange:
                ans += checkVal

    return ans


print("Year " + aocDate[0] + " Day " + aocDate[1] + " solution part 1:", solution1())
# not 29838185966
# not 30137928310 too low
# not 30138974355 too low
# not 30139274554
print("Year " + aocDate[0] + " Day " + aocDate[1] + " solution part 2:", solution2())