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


def remove_duplicates_sorted(head):
    cur = head
    while cur and cur.next:
        if cur.val == cur.next.val:
            cur.next = cur.next.next
        else:
            cur = cur.next
    return head
