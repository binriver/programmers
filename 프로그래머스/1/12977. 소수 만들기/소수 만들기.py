from itertools import combinations

def solution(nums):
    tmp = [sum(c) for c in combinations(nums, 3)]
    answer = 0
    
    for k in tmp:
        cnt = 2
        for i in range(2, int(k**0.5)+1):
            if k % i == 0:
                cnt += 1
                break
        if cnt == 2:
            answer += 1
    
    return answer