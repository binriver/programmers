def solution(babbling):
    answer = 0
    bab = ["aya", "ye", "woo", "ma"]
    
    for i in range(len(babbling)):
        for j in bab:
            if j*2 in babbling[i]:
                break
            babbling[i] = babbling[i].replace(j, " ")
        if babbling[i].replace(" ", "") == "":
            answer += 1
        
    return answer