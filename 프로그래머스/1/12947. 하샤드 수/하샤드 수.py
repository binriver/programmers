def solution(x):
    s = sum(int(i) for i in str(x))
    return x % s == 0