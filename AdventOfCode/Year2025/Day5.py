# NOTE: Had to change the splits from '\\' to '/' due to changing environment to Linux
aocDate = [__file__.split('/')[-2][4:], __file__.split('/')[-1][3:-3]]
inFile = ""
testing = 0
if testing:
    inFile = '/'.join(__file__.split('/')[:-1]) + "/InputTestFiles/d" + aocDate[1] + "_test.txt"
else:
    inFile = '/'.join(__file__.split('/')[:-1]) + "/InputRealFiles/d" + aocDate[1] + "_real.txt"


def getInput():
    ranges = []
    available = []
    onRanges = True

    with open(inFile, 'r') as f:
        for line in f:
            if line[-1] == '\n':
                line = line[:-1]

            if len(line) == 0:
                onRanges = False
            elif onRanges:
                line = line.split('-')
                ranges.append((int(line[0]), int(line[1])))
            else:
                available.append(int(line))
    
    return ranges,available
            

def solution1():
    ranges,available = getInput()
    ans = 0

    for a in available:
        isFresh = False

        for range in ranges:
            if range[0] <= a and a <= range[1]:
                isFresh = True
                break

        if isFresh:
            ans += 1

    return ans


def solution2():
    ranges,available = getInput()
    ans = 0

    #Looping until all overlapping ranges have been combined
    while True:
        #Indexes for which ranges to combine
        i1 = -1
        i2 = -1

        for i in range(0, len(ranges)-1):
            for j in range(i+1, len(ranges)):
                min1,max1 = ranges[i]
                min2,max2 = ranges[j]

                if min1 > max2 or max1 < min2:
                    continue
                else:
                    i1 = i
                    i2 = j

                
        #If the combine indexes haven't been overwritten, no combinations happened this iteration
        if i1 == -1:
            break
        #Otherwise, we combine the 2 ranges
        else:
            newRange = (min(ranges[i1][0], ranges[i2][0]), max(ranges[i1][1], ranges[i2][1]))
            testing and print("\tRemoving ranges", ranges[i1], ranges[i2], "and adding combined", newRange)
            ranges.pop(i2)
            ranges.pop(i1)
            ranges.append(newRange)

    #Counting all values in each range
    for r in ranges:
        ans += r[1] - r[0] + 1

    return ans


print("Year " + aocDate[0] + " Day " + aocDate[1] + " solution part 1:", solution1())
print("Year " + aocDate[0] + " Day " + aocDate[1] + " solution part 2:", solution2())