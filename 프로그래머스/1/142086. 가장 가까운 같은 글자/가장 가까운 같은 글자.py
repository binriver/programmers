def solution(s):
    result = {}
    answer = []
    for i in range(len(s)):
        if s[i] not in result:
            answer.append(-1)
        else:
            answer.append(i - result[s[i]])
        result[s[i]] = i
            
    return answer