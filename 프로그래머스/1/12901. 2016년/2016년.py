def solution(a, b):
    DAY = {
        "0":"FRI",
        "1":"SAT",
        "2":"SUN",
        "3":"MON",
        "4":"TUE",
        "5":"WED",
        "6":"THU",
    }
    
    month = [31, 29, 31, 30, 31, 30, 31, 31, 30, 31, 30]
    
    if a > 1:
        for i in range(a-1):
            b += month[i]
    
    b = (b-1) % 7
    
    return DAY[str(b)]