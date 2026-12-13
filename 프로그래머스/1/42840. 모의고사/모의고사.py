def solution(answers):
    l = len(answers)
    
    m1 = [1,2,3,4,5] * (l//5+1)
    m2 = [2,1,2,3,2,4,2,5] * (l//8+1)
    m3 = [3,3,1,1,2,2,4,4,5,5] * (l//10+1)
    
    a = sum([1 for i, j in zip(m1, answers) if i == j])
    b = sum([1 for i, j in zip(m2, answers) if i == j])
    c = sum([1 for i, j in zip(m3, answers) if i == j])
    
    M = max(a,b,c)
    
    if a == M and b == M and c == M:
        return [1, 2, 3]
    elif a == M and b == M and c != M:
        return [1, 2]
    elif a == M and b != M and c == M:
        return [1, 3]
    elif a != M and b == M and c == M:
        return [2, 3]
    elif a == M and b != M and c != M:
        return [1]
    elif a != M and b == M and c != M:
        return [2]
    elif a != M and b != M and c == M:
        return [3]