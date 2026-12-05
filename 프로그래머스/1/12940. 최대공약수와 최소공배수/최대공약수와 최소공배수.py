def solution(n, m):
    if n > m:
        for i in range(m, 0, -1):
            if n % i == 0 and m % i == 0:
                G = i
                break
    elif m > n:
        for j in range(n, 0, -1):
            if m % j == 0 and n % j == 0:
                G = j
                break
    else:
        G = n   
    return [G, n * m // G]