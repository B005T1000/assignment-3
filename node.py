"""Singly-linked list Node."""

class Node:
    """A node for a singly-linked list.

    Attributes:
        value: The value stored in the node.
        next: Reference to the next Node in the list (or None).
    """

    def __init__(self, value):
        self.value = value
        self.next = None

    def __repr__(self):
        return f"Node({self.value!r})"
    
    # A: Undo/redo systems need to keep track of a history of actions, and allow us to move backward (undo) and forward (redo). A stack is perfect here because of its Last-In, First-Out (LIFO) structure. Basically, Undo needs to reverse the most recent action first, which is exactly what a stack provides.
    # B: A help desk (or tech support system) is usually about serving customers in the order they arrived. That’s exactly what a queue is designed for, because it’s First-In, First-Out (FIFO).
    # C: Your implementations match the algorithmic needs for undo/redo and FIFO queues (O(1) for the operations you use). But Python list / deque are faster and more space-efficient in most real-world uses because they’re implemented in C and have better memory locality and more features. 