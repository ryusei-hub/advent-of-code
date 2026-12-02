import sys
from functools import lru_cache
from day2 import dictionary
from day2Distance import distance

@lru_cache(maxsize=None)
def dp(currentPos, remainingCounts):
    if all(count == 0 for count in remainingCounts):
        return 0
    
    maxDistance = 0
    
    for i, count in enumerate(remainingCounts):
        if count > 0:
            colour = list(dictionary.keys())[i]
            tempDistance = distance(dictionary[colour], currentPos)
            
            newRemainingCounts = list(remainingCounts)
            newRemainingCounts[i] -= 1
            newRemainingCounts = tuple(newRemainingCounts)
            
            newPos = dictionary[colour]
            totalDistance = tempDistance + dp(newPos, newRemainingCounts)
            
            if totalDistance > maxDistance:
                maxDistance = totalDistance
    
    return maxDistance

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
    
    remainingCounts = tuple(
        options_dictionary[colour] for colour in dictionary
    )
    
    result = dp(currentPos, remainingCounts)
    return result

if __name__ == "__main__":
    print(day2part2(sys.argv[1]))