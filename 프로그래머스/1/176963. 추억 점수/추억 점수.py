def solution(name, yearning, photo):
    answer = []
    for p in photo:
        tmp = 0
        for n, y in zip(name, yearning):
            if n in p:
                tmp += y
        answer.append(tmp)
    return answer