def solution(keymap, targets):
    answer = []
    km = dict()
    
    for k in keymap:
        for idx, key in enumerate(k):
            if key not in km:
                km[key] = idx + 1
            else:
                if km[key] > idx + 1:
                    km[key] = idx + 1

    for t in targets:
        cnt = 0
        for i in range(len(t)):
            if t[i] not in km:
                cnt = -1
                break
            else:
                cnt += km[t[i]]
        answer.append(cnt)
            
    return answer