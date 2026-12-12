def solution(n, arr1, arr2):
    answer = []
    for i, j in zip(arr1, arr2):
        tmp = format(i|j, f"0{n}b")
        tmp = tmp.replace("1", "#")
        tmp = tmp.replace("0", " ")
        answer.append(tmp)
    return answer