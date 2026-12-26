def solution(s):
    answer = 0    
    x = s[0]
    cnt = 0
    
    for i in range(len(s)):
        if x == s[i]:
            cnt += 1
        else:
            cnt -= 1
        if cnt == 0:
            answer += 1
            if i < len(s) -1:
                x = s[i+1]
    
    return answer+1 if cnt else answer