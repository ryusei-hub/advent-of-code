def distance(target, currentPos):
    result = target-currentPos
    if result < 0:
        result *= -1
        return (6-result) % 6
    elif result == 0:
        return 6
    else:
        return (target - currentPos) % 6