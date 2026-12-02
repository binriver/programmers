def solution(a, b):
    answer = 0
    for num_a, num_b in zip(a,b):
        answer += num_a * num_b
    return answer