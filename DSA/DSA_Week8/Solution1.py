class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def removeNodes(head):
    def reverse(head):
        prev = None
        while head:
            nxt = head.next
            head.next = prev
            prev = head
            head = nxt
        return prev

    head = reverse(head)
    max_val = head.val
    curr = head
    prev = head

    while curr:
        if curr.val < max_val:
            prev.next = curr.next  
        else:
            max_val = curr.val
            prev = curr
        curr = curr.next

    return reverse(head)


def build_list(arr):
    head = ListNode(arr[0])
    curr = head
    for val in arr[1:]:
        curr.next = ListNode(val)
        curr = curr.next
    return head

def print_list(head):
    res = []
    while head:
        res.append(str(head.val))
        head = head.next
    print("->".join(res))

head = build_list([5,2,13,3,8])
result = removeNodes(head)
print_list(result)  
