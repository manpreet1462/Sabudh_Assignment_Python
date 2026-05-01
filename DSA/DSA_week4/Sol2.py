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

def delete_middle(head):
    if not head or not head.next:  
        return None
    prev = None
    slow = head
    fast = head
    while fast and fast.next:
        prev = slow
        slow = slow.next
        fast = fast.next.next
    prev.next = slow.next
    return head
