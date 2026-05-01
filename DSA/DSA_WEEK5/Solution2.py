class Node:
    def __init__(self,val):
        self.val=val
        self.next=None

class LinkedList:
    def __init__(self):
        self.head=None
    def append(self,val):
        new=Node(val)
        if not self.head:
            self.head=new
            return
        temp=self.head
        while temp.next:
            temp=temp.next
        temp.next=new
    def pairSum(self):
        slow=fast=self.head
        while fast and fast.next:
            slow=slow.next
            fast=fast.next.next
        prev=None
        while slow:
            nxt=slow.next
            slow.next=prev
            prev=slow
            slow=nxt
        first,second=self.head,prev
        ans=0
        while second:
            ans=max(ans,first.val+second.val)
            first=first.next
            second=second.next
        return ans

l1=LinkedList()
for i in [5,4,2,1]:
    l1.append(i)
print(l1.pairSum())
l2=LinkedList()
for i in [4,2,2,3]:
    l2.append(i)
print(l2.pairSum())
