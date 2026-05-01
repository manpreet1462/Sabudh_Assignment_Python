class ListNode:
    def __init__(self,val=0,next=None):
        self.val=val
        self.next=next

def mergeTwoLists(list1,list2):
    dummy=ListNode()
    tail=dummy
    while list1 and list2:
        if list1.val<list2.val:
            tail.next=list1
            list1=list1.next
        else:
            tail.next=list2
            list2=list2.next
        tail=tail.next
    tail.next=list1 or list2
    return dummy.next

def printList(head):
    while head:
        print(head.val,end=" ")
        head=head.next
    print()

a1=ListNode(1,ListNode(2,ListNode(4)))
a2=ListNode(1,ListNode(3,ListNode(4)))
res=mergeTwoLists(a1,a2)
printList(res)
