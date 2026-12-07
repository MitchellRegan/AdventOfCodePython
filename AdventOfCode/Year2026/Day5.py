import sys # Used to get max recursion depth

aocDate = [__file__.split('/')[-2][4:], __file__.split('/')[-1][3:-3]]
inFile = ""
testing = 0
if testing:
    inFile = '/'.join(__file__.split('/')[:-1]) + "/InputTestFiles/d" + aocDate[1] + "_test.txt"
else:
    inFile = '/'.join(__file__.split('/')[:-1]) + "/InputRealFiles/d" + aocDate[1] + "_real.txt"


def getInput()->list[str]:
    inpt = []
    with open(inFile, 'r') as f:
        for line in f:
            inpt = line.replace('[', '').replace(']', '').split(' ')
    return inpt
            

def solution1():
    inpt = getInput()
    # Set of all numbers that can be reached by each valid permutation of 3 button presses.
    # Using a set because duplicates of each number aren't counted for the final answer.
    allNums = set()

    def pressButton(prevStr:str, btn:str)->str:
        """Function for handling the logic for specific button presses."""
        # If the command is just a number, we append it to the string
        if btn.isnumeric():
            if prevStr == '0':
                return btn
            return prevStr + btn
        # If the command performs multiplication
        elif btn[0] == '*':
            n1 = int(prevStr)
            n2 = int(btn[1:])
            return str(n1 * n2)
        # If the command performs division
        elif btn[0] == '/':
            n1 = int(prevStr)
            n2 = int(btn[1:])
            return str(n1 // n2)
        # If the command transforms one digit to another
        elif '->' in btn:
            n1, n2 = btn.split('->')
            return prevStr.replace(n1, n2)
        # If the backspace button is pressed, removes rightmost digit
        elif btn == "bksp":
            if len(prevStr) == 1:
                return '0'
            return prevStr[:-1]
        # If the OCT button is pressed, convert to octal string
        elif btn == "oct":
            dec = int(prevStr)
            return oct(dec)[2:]
        print("INVALID BUTTON??")
        return '0'

    # List for each permutation
    buttonPermutations = []
    for x in inpt:
        # Only including first button press if it's a number
        if x[0].isdigit():
            for y in inpt:
                for z in inpt:
                    btn1 = pressButton('0', x)
                    btn2 = pressButton(btn1, y)
                    btn3 = pressButton(btn2, z)
                    allNums.add(int(btn3))
                    #testing and print(f"\t{x}  {y}  {z} = {btn3}")
    
    return sum(allNums)

    
def solution2():
    inpt = getInput()

    # Set of tuples, each with (display:str, btn:str) instructions to be performed
    instructions = set()
    # Set of all unique display strings that have already been seen, which omits duplicates
    seen = set()

    # Initializing the first set of instructions to be performed on starting display '0'
    for i in inpt:
        instructions.add(('0', i))

    count = 0

    # Iterating through each instruction to perform, one at a time
    while instructions:
        d, btn = instructions.pop()

        if testing:
            count += 1
            if count % 100 == 0:
                print(f"Current count: {count}, Seen: {len(seen)}")

        newResult = ''

        # If the command is just a number, we append it to the string
        if btn.isnumeric():
            if d == '0':
                newResult = btn
            else:
                newResult = d + btn
        # If the command performs multiplication
        elif btn[0] == '*':
            n1 = int(d)
            n2 = int(btn[1:])
            newResult = str(n1 * n2)
        # If the command performs division
        elif btn[0] == '/':
            n1 = int(d)
            n2 = int(btn[1:])
            newResult = str(n1 // n2)
        # If the command transforms one digit to another
        elif '->' in btn:
            n1, n2 = btn.split('->')
            newResult = d.replace(n1, n2)
        # If the backspace button is pressed, removes rightmost digit
        elif btn == "bksp":
            if len(d) == 1:
                newResult = '0'
            else:
                newResult = d[:-1]
        # If the OCT button is pressed, convert to octal string
        elif btn == "oct":
            dec = int(d)
            newResult = oct(dec)[2:]
        else:
            print(f"-------- Invalid button press? Display: {d}, Button: {btn}")
            continue

        # If the new resulting display has been seen or is bigger than 4 digits long, it's ignored
        if newResult in seen:
            continue
        if len(newResult) > 4:
            continue

        # Otherwise, the display is new, so we store it in the seen set and add the new instructions
        # to the set of instructions to perform on this display
        seen.add(newResult)
        for i in inpt:
            instructions.add((newResult, i))

    # Once there are no more steps to perform, we can add up all resulting displays
    return sum([int(_) for _ in seen])

print("Year " + aocDate[0] + " Day " + aocDate[1] + " solution part 1:", solution1())
print("Year " + aocDate[0] + " Day " + aocDate[1] + " solution part 2:", solution2())