def solution(k, m, score):
    answer = 0
    if len(score) < m:
        return 0
    
    score = sorted(score)
    
    for i in range(len(score)%m, len(score), m):
        answer += score[i] * m
        
    return answer