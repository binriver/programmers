def solution(wallet, bill):
    width = max(wallet)
    length = min(wallet)
    bill[0], bill[1] = max(bill), min(bill)
    answer = 0
    
    while bill[0] > width or bill[1] > length:
        bill[0] = bill[0] // 2
        bill[0], bill[1] = max(bill), min(bill)
        answer += 1
        
    return answer
    