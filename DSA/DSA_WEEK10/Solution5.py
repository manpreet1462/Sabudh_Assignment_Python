class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def insertBeforeMiddle(head, value):
    if not head:
        return ListNode(value)
    slow, fast = head, head
    prev = None
    while fast and fast.next:
        prev = slow
        slow = slow.next
        fast = fast.next.next
    new_node = ListNode(value)
    if prev:
        prev.next = new_node
        new_node.next = slow
        return head
    else:
        new_node.next = head
        return new_node