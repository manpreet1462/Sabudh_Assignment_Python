def deleteLastOccurrence(head, key):
    last = None
    prev_last = None
    current = head
    prev = None
    while current:
        if current.val == key:
            prev_last = prev
            last = current
        prev = current
        current = current.next
    if last:
        if prev_last:
            prev_last.next = last.next
        else:
            head = head.next
    return head