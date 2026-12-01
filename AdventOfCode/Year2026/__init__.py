print("===================== Year 2026 =====================")
while True:
    i = input(" - What day: ")
    
    try:
        if i == '1':
            from Year2026 import Day1
        elif i == '2':
            from Year2026 import Day2
        elif i == '3':
            from Year2026 import Day3
        elif i == '4':
            from Year2026 import Day4
        elif i == '5':
            from Year2026 import Day5
        elif i == '6':
            from Year2026 import Day6
        elif i == '7':
            from Year2026 import Day7
        elif i == '8':
            from Year2026 import Day8
        elif i == '9':
            from Year2026 import Day9
        elif i == '10':
            from Year2026 import Day10
        elif i == '11':
            from Year2026 import Day11
        elif i == '12':
            from Year2026 import Day12
        else:
            print("Done")
            break
    except Exception as e:
        print("Day", i, "has no solution currently. Try again.")
        print("ERROR:", e)