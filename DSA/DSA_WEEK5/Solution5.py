class SparseVector:
    def __init__(self,nums):
        self.data={i:v for i,v in enumerate(nums) if v!=0}
    def dotProduct(self,vec):
        return sum(self.data[i]*vec.data.get(i,0) for i in self.data)

v1=SparseVector([1,0,0,2,3])
v2=SparseVector([0,3,0,4,0])
print(v1.dotProduct(v2))
v3=SparseVector([0,1,0,0,0])
v4=SparseVector([0,0,0,0,2])
print(v3.dotProduct(v4))
v5=SparseVector([0,1,0,0,2,0,0])
v6=SparseVector([1,0,0,0,3,0,4])
print(v5.dotProduct(v6))
