import bisect

def successful_pairs(spells, potions, success):
    potions.sort()
    res = []
    m = len(potions)
    
    for spell in spells:
        min_val = (success + spell - 1) // spell  # ceiling division
        idx = bisect.bisect_left(potions, min_val)
        res.append(m - idx)
    return res



    