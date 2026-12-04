def solution(arr):
    i = 0
    answer = []
    arr.append(10)
    while i < len(arr)-1:
        if arr[i] != arr[i+1]:
            answer.append(arr[i])
        i += 1
    return answer
            