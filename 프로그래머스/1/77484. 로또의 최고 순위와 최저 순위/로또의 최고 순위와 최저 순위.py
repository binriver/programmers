def solution(lottos, win_nums):
    win = 7
    cnt = lottos.count(0)
    
    for i in lottos:
        if i in win_nums:
            win -= 1
            
    a, b = win-cnt, win
    if a == 7:
        a = 6
    if b == 7:
        b = 6
    return [a, b]