import sys

dictionary = {
    'r': 0,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5
}

def day2(program):
    result = 0
    currentPos = 0
    
    for char in program:
        target = dictionary[char]
        tempResult = (target - currentPos) % 6
        if tempResult < 0:
            tempResult *= -1
            result += (6-tempResult) % 6
        elif tempResult == 0:
            result += 6
        else:
            result += tempResult
        currentPos = target
    return result
    
print(day2(sys.argv[1]))