def solution(strings, n):
    return sorted(sorted(strings), key= lambda x: x[n])

"""
tmp = dict()
    
    for s in strings:
        tmp[s] = s[n]
    
    result = dict(sorted(tmp.items(), key= lambda x: (x[1], x[0])))
    
    return [i for i in result.keys()]
"""