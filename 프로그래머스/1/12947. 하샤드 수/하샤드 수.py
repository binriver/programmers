def solution(x):
    s = sum([int(i) for i in str(x)])
    return False if x % s else True