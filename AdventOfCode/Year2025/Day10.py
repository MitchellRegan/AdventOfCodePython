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
            line = line.split(' ')

            lights = ''.join([x for x in line[0][1:-1]])

            jolts = line[-1][1:-1]
            jolts = [int(x) for x in jolts.split(',')]

            buttons = []
            for b in line[1:-1]:
                newButton = [int(x) for x in b[1:-1].split(',')]
                buttons.append(newButton)

            inpt.append((lights, buttons, jolts))
    
    return inpt
            

def fewestButtons_v1(targetLights:int, buttons:list, currLights:int=0, numPresses:int=0, currBest:float=float('inf'), seenMemo:dict={})->int:
    """
    Recursive function using memoization to DFS all possible button presses to find the minimum number of button presses to reach the target light config.

    :param int targetLights: The light configuration to reach by pressing buttons. Int represents binary positions.
    :param list buttons: List of ints representing all button press options that change the current light configuration.
    :param int currLights: The current configuration of off/on lights. Int represents binary positions.
    :param int numPresses: The number of buttons that have been pressed to get to this current configuration. Defaults to 0.
    :param float currBest: A previously-best option that's already been found, allowing for an early exit to the recursion.
    :param dict seenMemo: Stores previously-seen light configurations. Key: Int for light config seen. Value-Pair: Int for the number of presses it took to get to that config.
    :returns int: The fewest number of button presses needed to get to the target light configuration from this starting light config.
    """
    #Recursion breakers
    if targetLights == currLights:
        testing and print("++ Target found in", currBest)
        return numPresses
    #If a previously found best result has been seen and this recursion hasn't found the target in that many presses, early exit
    if numPresses >= currBest:
        testing and print("- numPresses", numPresses, "surpassed the currBest", currBest)
        return currBest
    #If this configuration has already been seen before in fewer presses, this recursion looped back and is irrelevant
    if currLights in seenMemo and seenMemo[currLights] <= numPresses:
        testing and print("- currLights", currLights, "already in memo")
        return currBest
    
    #Clearing the memo if this is the first recursion
    if numPresses == 0:
        seenMemo = {}

    #Adding this configuration to our memo
    seenMemo[currLights] = numPresses
    testing and print("---- Adding", currLights, "to memo", seenMemo)
    
    #Itarating through all possible button presses to find the best result
    best = currBest
    for b in buttons:
        best = min(best, fewestButtons_v1(targetLights, buttons, currLights^b, numPresses+1, best, seenMemo))
    return best


def solution1():
    inpt = getInput()
    ans = 0

    for line in inpt:
        lights, buttons, jolts = line
        
        #Converting the target light config AND buttons to binary and use buttons for XOR operations
        for i in range(len(buttons)):
            boolArr = ['0']*len(lights)
            for b in buttons[i]:
                boolArr[b] = '1'
            buttonInt = int(''.join(boolArr), 2)
            buttons[i] = buttonInt

        targetLights = lights.replace('.', '0').replace('#', '1')
        targetLights = int(targetLights, 2)

        #Using the recursive function to find the fewest presses for this input row
        minButtonPresses = fewestButtons_v1(targetLights, buttons)
        ans += minButtonPresses

    return ans


def fewestButtons_v2(targetJolts:list, buttons:list, currJolts:list, numPresses:int=0, currBest:float=float('inf'), seenMemo:dict={})->int:
    """
    Recursive function using memoization to DFS all possible button presses to find the minimum number of button presses to reach the target joltage counters.

    :param list targetJolts: List of ints representing the number of jolts required for each index.
    :param list buttons: List of ints representing all button press options that change the current light configuration.
    :param list currJolts: List of ints representing the current number of jolts for each index.
    :param int numPresses: The number of buttons that have been pressed to get to this current configuration. Defaults to 0.
    :param float currBest: A previously-best option that's already been found, allowing for an early exit to the recursion.
    :param dict seenMemo: Stores previously-seen jolt configurations. Key: Int for light config seen. Value-Pair: Int for the number of presses it took to get to that config.
    :returns int: The fewest number of button presses needed to get to the target light configuration from this starting light config.
    """
    if currJolts == targetJolts:
        testing and print("++ Target found in", currBest)
        return numPresses
    #If a previously found best result has been seen and this recursion hasn't found the target in that many presses, early exit
    if numPresses >= currBest:
        return currBest
    
    currJoltsTuple = tuple(currJolts)
    #If this configuration has already been seen before in fewer presses, this recursion looped back and is irrelevant
    if currJoltsTuple in seenMemo and seenMemo[currJoltsTuple] <= numPresses:
        return currBest
    
    #Clearing the memo if this is the first recursion
    if numPresses == 0:
        seenMemo = {}

    #Adding this configuration to our memo
    seenMemo[currJoltsTuple] = numPresses
    
    #Itarating through all possible button presses to find the best result
    best = currBest
    for b in buttons:
        #Copying the current joltage and adding the new jolts from this button
        nextJolt = [x for x in currJolts]
        isValid = True
        for j in b:
            nextJolt[j] += 1
            if nextJolt[j] > targetJolts[j]:
                isValid = False
                break

        #If this button press doesn't make the current jolt config too large, we pass it to the next recursion
        if isValid:
            best = min(best, fewestButtons_v2(targetJolts, buttons, nextJolt, numPresses+1, best, seenMemo))
    return best
    


def solution2():
    inpt = getInput()
    ans = 0

    for line in inpt:
        lights, buttons, jolts = line
        
        #Starting jolt config is all 0s
        startingJolts = [0]*len(jolts)

        #Sorting the buttons so that the ones that hit the most indices are earlier
        buttons.sort(reverse=True, key=lambda x:len(x))

        #Using the recursive function to find the fewest presses for this input row
        minButtonPresses = fewestButtons_v2(jolts, buttons, startingJolts)
        ans += minButtonPresses
        break

    return ans


#print("Year " + aocDate[0] + " Day " + aocDate[1] + " solution part 1:", solution1())
import time
start = time.time()
print("Year " + aocDate[0] + " Day " + aocDate[1] + " solution part 2:", solution2())
end = time.time()
print("Answer found in", end-start, "sec")