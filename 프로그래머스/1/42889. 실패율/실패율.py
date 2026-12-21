def solution(N, stages):
    block_stage = dict()
    for i in range(1, N+2):
        block_stage[f"{i}"] = 0
        
    for s in set(stages):
        block_stage[f"{s}"] = stages.count(s)
            
    tmp = len(stages)
    
    for k, v in block_stage.items():
        if tmp == 0:
            fail = 0
        else:
            fail = v / tmp
            tmp -= v
        block_stage[k] = fail
    
    del block_stage[f"{N+1}"]
    answer = [int(k) for k in sorted(block_stage, key=lambda k: (-block_stage[k], int(k)))]
    
    return answer