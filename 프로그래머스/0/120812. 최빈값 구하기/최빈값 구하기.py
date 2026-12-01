def solution(array):
    counter = 0
    for i in set(array):
        c = array.count(i)
        if c > counter:
            counter = c
            answer = i
        elif c == counter:
            answer = -1
            
    return answer