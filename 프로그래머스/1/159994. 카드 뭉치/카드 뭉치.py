def solution(cards1, cards2, goal):
    i, j = 0, 0
    
    for w in goal:
        if i < len(cards1) and w == cards1[i]:
            i += 1
        elif j < len(cards2) and w == cards2[j]:
            j += 1
        else:
            return "No"
    
    return "Yes"