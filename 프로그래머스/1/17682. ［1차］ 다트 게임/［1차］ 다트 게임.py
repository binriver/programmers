def solution(dartResult):
    dart = {"S":1, "D":2, "T":3}
    tmp = []
    t = ""
    
    for i in dartResult:
        if i.isdecimal():
            t += i
        elif i in "SDT":
            tmp.append(int(t) ** dart[i])
            t = ""
        else:
            if i == "*":
                tmp[-2:] = [x*2 for x in tmp[-2:]]
            else:
                tmp[-1] = tmp[-1]*(-1)
                    
    answer = sum(tmp)
    
        
    return answer