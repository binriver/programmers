def solution(n, m, section):
    answer = 1
    painted_end = section[0]
    
    for i in section:
        if i > painted_end + m - 1:
            answer += 1
            painted_end = i
        
    return answer