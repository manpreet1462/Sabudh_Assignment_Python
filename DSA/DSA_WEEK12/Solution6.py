def gen(arr,k,p=""):
    if len(p)==k:
        print(p)
        return
    for c in arr:
        gen(arr,k,p+c)

gen(['a','b'],3)
