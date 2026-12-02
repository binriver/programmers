def solution(n):
    x = n ** 0.50
    if x % 1 == 0:
        return (x+1)**2
    else:
        return -1
    