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
            inpt.append(line.strip())
    
    return inpt
            

def solution1():
    inpt = getInput()
    
    ans = 0

    for line in inpt:
        n = len(line)

        # If all letters are ?, or there's only one valid letter, then 1 letter is all we need
        if line.count('?') == n or line.count('?') == n-1:
            testing and print(f"\t{line} = 1 (single letter)")
            ans += 1

    return ans

    
def solution2():
    inpt = getInput()
    
    return


print("Year " + aocDate[0] + " Day " + aocDate[1] + " solution part 1:", solution1())
print("Year " + aocDate[0] + " Day " + aocDate[1] + " solution part 2:", solution2())