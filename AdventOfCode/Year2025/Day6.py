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
    #Separating all of the values into their own columns
    for i in range(0, len(inpt)):
        line = inpt[i]

        if line[0] == '+' or line[0] == '*':
            line = [x for x in line if x != ' ']
        else:
            line = [int(x) for x in line.split(' ') if x != '']

        inpt[i] = line
    ans = 0

    for col in range(len(inpt[0])):
        if inpt[-1][col] == '+':
            colSum = 0
            for row in range(len(inpt)-1):
                colSum += inpt[row][col]
            testing and print("Column", col, "sum:", colSum)
            ans += colSum
        else:
            colProd = 1
            for row in range(len(inpt)-1):
                colProd *= inpt[row][col]
            testing and print("Column", col, "product:", colProd)
            ans += colProd

    return ans


def solution2():
    inpt = getInput()
    ans = 0
    rows = len(inpt)
    cols = len(inpt[0])

    #Iterating through each column backwards (right-to-left)
    valList = []
    for col in range(cols-1, -1, -1):
        valStr = ''.join([inpt[row][col] for row in range(rows) if inpt[row][col] != ' '])
        testing and print("Col", col, "value string:", valStr)

        if valStr != '':
            if valStr[-1] == '+':
                valList.append(int(valStr[:-1]))
                groupSum = sum(valList)
                valList = []
                testing and print("\tGroup Sum:", groupSum)
                ans += groupSum
            elif valStr[-1] == '*':
                valList.append(int(valStr[:-1]))
                groupProd = 1
                for val in valList:
                    groupProd *= val
                valList = []
                testing and print("\tGroup Product:", groupProd)
                ans += groupProd
            else:
                valList.append(int(valStr))

    return ans


print("Year " + aocDate[0] + " Day " + aocDate[1] + " solution part 1:", solution1())
print("Year " + aocDate[0] + " Day " + aocDate[1] + " solution part 2:", solution2())