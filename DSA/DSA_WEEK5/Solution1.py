class Node:
    def __init__(self, data):
        self.data = data   
        self.next = None      


class LinkedList:
    def __init__(self):
        self.head = None

    def insert_at_beginning(self, new_data):
        new_node = Node(new_data)  
        new_node.next = self.head 
        self.head = new_node       

    def print_list(self):
        temp = self.head
        while temp:
            print(temp.data, end="->" if temp.next else "")
            temp = temp.next
        print() 

print("TEST CASE 1:")   
list1 = LinkedList()
for val in [5, 4, 3, 2][::-1]:  
    list1.insert_at_beginning(val)
print("Original List:")
list1.print_list()
list1.insert_at_beginning(1)
print("After adding 1 at start:")
list1.print_list()
print()

print("TEST CASE 2:")
list2 = LinkedList()
for val in [2, 1, 7, 5, 2, 3][::-1]:
    list2.insert_at_beginning(val)
print("Original List:")
list2.print_list()
list2.insert_at_beginning(9)
print("After adding 9 at start:")
list2.print_list()
