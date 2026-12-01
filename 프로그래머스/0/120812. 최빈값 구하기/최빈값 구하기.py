def solution(array):
    counter = 0
    
    for i in set(array):
        if array.count(i) > counter:
            counter = array.count(i)
            answer = i
        elif array.count(i) == counter:
            answer = -1
            
    return answer