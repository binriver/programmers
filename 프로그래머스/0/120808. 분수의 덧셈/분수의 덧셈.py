def solution(numer1, denom1, numer2, denom2):
    answer = [numer1*denom2 + numer2*denom1, denom1*denom2]
    n, d = answer[0], answer[1]
    
    for i in range(2, d+1):
        if answer[0] % i == 0 and answer[1] % i == 0:
            answer[0] //= i
            answer[1] //= i
            
    for j in range(2, n+1):
        if answer[0] % j == 0 and answer[1] % j == 0:
            answer[0] //= j
            answer[1] //= j
            
    return answer
            