def solution(arr, divisor):
    arr = sorted(arr)
    answer = [i for i in arr if i % divisor == 0]
    
    return answer if answer else [-1]