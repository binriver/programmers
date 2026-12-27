def solution(lottos, win_nums):
    num = 0
    win = [6, 6, 5, 4, 3, 2, 1]
    cnt = lottos.count(0)
    
    for i in lottos:
        if i in win_nums:
            num += 1
            
    return [win[num+cnt], win[num]]