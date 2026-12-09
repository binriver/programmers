def solution(s, n):
    answer = ""
    for w in s:
        if 65 <= ord(w) <= 90:
            if ord(w) + n <= 90:
                answer += chr(ord(w)+n)
            else:
                answer += chr(ord(w)+n-26)
        elif 97 <= ord(w) <= 122:
            if ord(w) + n <= 122:
                answer += chr(ord(w)+n)
            else:
                answer += chr(ord(w)+n-26)
        else:
            answer += " "    
            
    return answer