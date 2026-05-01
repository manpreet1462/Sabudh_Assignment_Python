class Node:
    def __init__(self,val):
        self.val=val
        self.next=None

def rotate(head,k):
    if not head or k==0:
        return head
    t=head
    c=1
    while t.next:
        t=t.next
        c+=1
    k%=c
    if k==0:
        return head
    t.next=head
    for _ in range(k):
        t=t.next
    h=t.next
    t.next=None
    return h
