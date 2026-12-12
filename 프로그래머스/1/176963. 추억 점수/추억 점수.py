def solution(name, yearning, photo):
    answer = []
    for l in photo:
        tmp = 0
        for n, y in zip(name, yearning):
            tmp += l.count(n) * y
        answer.append(tmp)
    return answer