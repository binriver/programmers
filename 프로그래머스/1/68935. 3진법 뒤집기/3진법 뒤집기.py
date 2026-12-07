def solution(n):
    answer = ""
    result = 0
    
    while n > 0:
        answer += str(n % 3)
        n //= 3
        
    i = 0
    for j in answer[::-1]:
        result += int(j)*(3**i)
        i += 1
        
    return result