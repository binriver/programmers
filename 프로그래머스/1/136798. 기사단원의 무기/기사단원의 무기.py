def solution(number, limit, power):
    answer = 0
    for num in range(1, number+1):
        tmp = 0
        for i in range(1, int(num**0.5)+1):
            if i ** 2 == num:
                tmp += 1
            elif num % i == 0:
                tmp += 2
        if tmp <= limit:
            answer += tmp
        else:
            answer += power
        
    return answer
