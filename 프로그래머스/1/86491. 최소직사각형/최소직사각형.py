def solution(sizes):
    width, length = 0, 0
    for idx, i in enumerate(sizes):
        a, b = sizes[idx][0], sizes[idx][1]
        if max(a,b) > width:
            width = max(a,b)
        if min(a,b) > length:
            length = min(a,b)
    
    return width * length
        