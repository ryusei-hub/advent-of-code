import sys
import heapq

from convertToList import convert_to_list
def day1(ids):
    result = 1
    countOfIds = {}
    for id in ids:
        if id in countOfIds:
            countOfIds[id] -= 1
        else:
            countOfIds[id] = -1
    
    heap = []
    #convert dictionary to list
    for count in countOfIds.values():
        heap.append(count)
    
    heapq.heapify(heap)
    
    new_dict = {}
    
    for i in range(0,3):
        for k,v in countOfIds.items():
            if v == heap[i] and (k,v) not in new_dict.items():
                result *= k
                new_dict[k] = v
                break
    
    return result

print(day1(convert_to_list(sys.argv[1])))