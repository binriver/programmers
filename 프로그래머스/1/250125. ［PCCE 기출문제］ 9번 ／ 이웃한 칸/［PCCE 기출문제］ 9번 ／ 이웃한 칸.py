def solution(board, h, w):
    answer = 0
    d = [[-1, 0], [1, 0], [0, -1], [0, 1]]
    limit = len(board)
    
    for dh, dw in d:
        if 0 <= h + dh < limit and 0 <= w + dw < limit:
            if board[h][w] == board[h+dh][w+dw]:
                answer += 1
            
    return answer