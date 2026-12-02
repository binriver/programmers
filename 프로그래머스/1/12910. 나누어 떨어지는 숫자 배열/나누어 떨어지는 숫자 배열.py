def solution(arr, divisor):
    return [i for i in sorted(arr) if not i % divisor] or [-1]