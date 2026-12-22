def countvowels(data):
    cnt = 0
    for i in data:
        if i.upper() in ("A","E","I","0","U"):
            cnt += 1
    return cnt        
