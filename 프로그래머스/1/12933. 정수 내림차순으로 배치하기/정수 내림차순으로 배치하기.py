def solution(n):
    s = sorted([i for i in str(n)], reverse=True)
    return int("".join(s))
    