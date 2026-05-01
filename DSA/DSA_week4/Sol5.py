class Node:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def build_list(arr):
    head = None
    tail = None
    for x in arr:
        node = Node(x)
        if not head:
            head = node
            tail = node
        else:
            tail.next = node
            tail = node
    return head

def print_list(head):
    out = []
    while head:
        out.append(str(head.val))
        head = head.next
    print(" -> ".join(out) + " -> NULL")

def reverse_list(head):
    prev = None
    cur = head
    while cur:
        nxt = cur.next
        cur.next = prev
        prev = cur
        cur = nxt
    return prev 


def add_one(head):
    head = reverse_list(head)
    carry = 1
    cur = head
    prev = None
    while cur and carry:
        s = cur.val + carry
        cur.val = s % 10
        carry = s // 10
        prev = cur
        cur = cur.next
    if carry: 
        prev.next = Node(carry)
    head = reverse_list(head)
    return head
