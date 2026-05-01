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


def second_last(head):
    if not head or not head.next:
        return None  
    cur = head
    while cur.next and cur.next.next:
        cur = cur.next
    return cur  

