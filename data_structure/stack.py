from data_structure.linked_list import Node


class Stack:
    """
    Time Complexity: O(1): push pop peek don't need traversal throuth each element
    Space Complexity: O(n)
    """
    def __init__(self):
        self.head = None

    def is_empty(self):
        return self.head is None
    
    def push(self, new_data):
        new_node = Node(new_data)
        new_node.next = self.head
        self.head = new_node

    def pop(self):
        if self.is_empty():
            raise IndexError("Stacm is empty")
        temp = self.head
        self.head = self.head.next
        data = temp.data
        del temp
        return data

    def peek(self):
        if not self.is_empty():
            return self.head.data
        else:
            return None

    def display(self):
        current = self.head
        while current:
            print(current.data)
            current = current.next
