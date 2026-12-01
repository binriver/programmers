def solution(array):
    answer = [0]
    for i in set(array):
        c = array.count(i)
        if c > answer[0]:
            answer[0] = c
            result = i
        elif c == answer[0]:
            result = -1
            
    return result