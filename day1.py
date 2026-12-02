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

    for k, v in countOfIds.items():
        heap.append((v, k))

    heapq.heapify(heap)

    for i in range(3):
        count, id = heapq.heappop(heap)
        result *= id

    return result

if __name__ == "__main__":
    print(day1(convert_to_list(sys.argv[1])))