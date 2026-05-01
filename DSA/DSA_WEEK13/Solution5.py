def decrypt(code,k):
    n=len(code)
    if k==0:
        return [0]*n
    res=[0]*n
    s=0
    a=1 if k>0 else -1
    k=abs(k)
    for i in range(1,k+1):
        s+=code[(i)%n]
    for i in range(n):
        res[i]=s
        s-=code[(i+1)%n]
        s+=code[(i+1+k)%n]
    return res
