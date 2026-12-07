def solution(s):
    answer = ""
    i = 0
    mode = 0
    while len(answer) != len(s):
        if s[i] == " ":
            answer += " "
            mode = 0
            i += 1
            continue
        if not mode:
            answer += s[i].upper()
            mode = 1
        else:
            answer += s[i].lower()
            mode = 0
        i += 1
    return answer