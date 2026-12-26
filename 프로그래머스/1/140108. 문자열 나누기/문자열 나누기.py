def solution(s):
    answer = 0
    s = list(s)
    
    x = s[0]
    cnt_s, cnt_d = 0, 0
    for i in range(len(s)):
        if x == s[i]:
            cnt_s += 1
        else:
            cnt_d += 1
        if cnt_s == cnt_d:
            answer += 1
            cnt_s, cnt_d = 0, 0
            if i < len(s) -1:
                x = s[i+1]
    if cnt_s != cnt_d:
        answer += 1
    
    return answer