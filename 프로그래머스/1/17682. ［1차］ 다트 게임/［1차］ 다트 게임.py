def solution(dartResult):
    dart = {"S":1, "D":2, "T":3, "*":2, "#":-1}
    tmp = []
    t = ""
    cnt = 0
    
    for idx, i in enumerate(dartResult):
        if i.isdecimal():
            t += i
        elif i in "SDT":
            tmp.append(int(t) ** dart[i])
            t = ""
            cnt += 1
        else:
            if cnt == 1:
                tmp[0] *= dart[i]
            elif cnt == 2:
                if i == "*":
                    tmp[0] *= dart[i]
                    tmp[1] *= dart[i]
                else:
                    tmp[1] *= dart[i]
            else:
                if i == "*":
                    tmp[1] *= dart[i]
                    tmp[2] *= dart[i]
                else:
                    tmp[2] *= dart[i]
                    
    answer = sum(tmp)
    
        
    return answer