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


def add_two_numbers(l1, l2):
    l1 = reverse_list(l1)
    l2 = reverse_list(l2)

    carry = 0
    dummy = Node(0)
    tail = dummy

    p1 = l1
    p2 = l2
    while p1 or p2 or carry:
        v1 = p1.val if p1 else 0
        v2 = p2.val if p2 else 0
        s = v1 + v2 + carry
        carry = s // 10
        tail.next = Node(s % 10)
        tail = tail.next
        if p1: p1 = p1.next
        if p2: p2 = p2.next

    res = reverse_list(dummy.next)
    return res
