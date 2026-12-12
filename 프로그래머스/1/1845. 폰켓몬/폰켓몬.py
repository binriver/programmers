def solution(nums):
    l = len(set(nums))
    if l > len(nums)//2:
        return len(nums)//2
    else:
        return l