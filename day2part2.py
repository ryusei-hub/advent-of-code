import sys
from day2 import dictionary
from day2Distance import distance

def day2part2(program):
    options_dictionary = {
        'r': -1,
        'o': 0,
        'y': 0,
        'g': 0,
        'b': 0,
        'v': 0
    }
    result = 0
    currentPos = 0
    
    for char in program: #O(n) time
        options_dictionary[char] += 1
    
    while any(count > 0 for count in options_dictionary.values()):
        bestColour = max(
            (colour for colour, count in options_dictionary.items() if count > 0),
            key=lambda colour: distance(dictionary[colour], currentPos)
        )
        result += distance(dictionary[bestColour], currentPos)
        currentPos = dictionary[bestColour]
        options_dictionary[bestColour] -= 1
    
    return result

if __name__ == "__main__":
    print(day2part2(sys.argv[1]))