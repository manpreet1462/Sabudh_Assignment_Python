def max_product_triplet(arr):
    arr.sort()
    n = len(arr)
    
    option1 = arr[-1] * arr[-2] * arr[-3]
    option2 = arr[0] * arr[1] * arr[-1]
    
    if option1 > option2:
        return (arr[-3], arr[-2], arr[-1])
    else:
        return (arr[0], arr[1], arr[-1])

