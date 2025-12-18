# NOTE: Had to change the splits from '\\' to '/' due to changing environment to Linux
aocDate = [__file__.split('/')[-2][4:], __file__.split('/')[-1][3:-3]]
inFile = ""
testing = 0
if testing:
    inFile = '/'.join(__file__.split('/')[:-1]) + "/InputTestFiles/d" + aocDate[1] + "_test.txt"
else:
    inFile = '/'.join(__file__.split('/')[:-1]) + "/InputRealFiles/d" + aocDate[1] + "_real.txt"


def getInput():
    instructions = []

    with open(inFile, 'r') as f:
        for line in f:
            amt = int(line[1:])
            if line[0] == 'L':
                amt *= -1
            instructions.append(amt)
    
    return instructions
            

def solution1():
    instructions = getInput()
    val = 50
    ans = 0

    for i in instructions:
        val += i

        val = abs(val % 100)
        if val == 0:
            ans += 1


    return ans


def solution2():
    val = 50
    count = 0
    instructions = getInput()

    for i in instructions:
        addedAmt = i
        if abs(i) >= 100:
            addedAmt = i % 100
            addedCount = i // 100
            if i < 0:
                addedAmt = i % -100
                addedCount = i // -100
            count += addedCount

        if val == 0 and addedAmt < 0:
            val = 100
        elif val == 100 and addedAmt > 0:
            val = 0
        val += addedAmt
        
        if val == 0 or val == 100:
            count += 1
        elif val > 100:
            count += 1
            val -= 100
        elif val < 0:
            count += 1
            val += 100

    return count


print("Year " + aocDate[0] + " Day " + aocDate[1] + " solution part 1:", solution1())
print("Year " + aocDate[0] + " Day " + aocDate[1] + " solution part 2:", solution2())