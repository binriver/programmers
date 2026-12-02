def solution(s):
    Pp_num, Yy_num = 0, 0
    
    for i in s:
        if i in "Pp":
            Pp_num += 1
        elif i in "Yy":
            Yy_num += 1
    
    return Pp_num == Yy_num