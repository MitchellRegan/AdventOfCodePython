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
            inpt.append(line.strip().split(' ')[-1])
    
    inpt[1] = int(inpt[1])
    inpt[2] = int(inpt[2])
    return inpt
            

def solution1():
    seed, pwStart, pwLen = getInput()

    encodeStr = seed
    currLen = len(seed)
    n = 1
    while currLen < pwStart + pwLen:
        nextChunk = encodeStr[n-1:n-1+n]
        nextChunk = nextChunk[::-1]
        currLen += n
        encodeStr += nextChunk
        n += 1
    
    return encodeStr[pwStart-1:pwStart+pwLen-1]

    
def solution2():
    seed, pwStart, pwLen = getInput()

    encodeStr = seed
    currLen = len(seed)
    n = 0
    while n < 100:
        n += 1
        nextChunk = encodeStr[n-1:n-1+n]
        nextChunk = nextChunk[::-1]
        currLen += n
        encodeStr += nextChunk
        
        # There are no duplicate letters in either input seed.
        # Run several loops while keeping track of the index value where
        # each letter ends up.
        # See if there's a repeating formula from index-to-index in order
        # to predict where a specific letter will end up at a certain range.
        # Use that formula to get the letter at each index in the output.
        
    return encodeStr[pwStart-1:pwStart+pwLen-1]


print("Year " + aocDate[0] + " Day " + aocDate[1] + " solution part 1:", solution1())
print("Year " + aocDate[0] + " Day " + aocDate[1] + " solution part 2:", solution2())