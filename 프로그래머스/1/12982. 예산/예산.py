def solution(d, budget):
    answer = 0
    for i in sorted(d):
        if budget > i:
            answer += 1
            budget -= i
        elif budget < i:
            break
        else:
            answer += 1
            break
    return answer