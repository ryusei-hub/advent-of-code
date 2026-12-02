import sys

from day2Distance import distance

dictionary = { #O(1) space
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
    
    for char in program: #O(n) time
        target = dictionary[char] #O(1) lookup
        result += distance(target, currentPos)
        currentPos = target
    return result

if __name__ == "__main__":
    print(day2(sys.argv[1]))