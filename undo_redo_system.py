# Import the Node class you created in node.py
from node import Node

# Implement your Stack class here
class Stack:
    """A simple stack implemented using Node objects.

    The top of the stack is the head of a singly-linked list.
    """

    def __init__(self):
        self.top = None

    def push(self, value):
        """Push a new value onto the stack."""
        node = Node(value)
        node.next = self.top
        self.top = node

    def pop(self):
        """Pop the top value from the stack and return it. Returns None if stack is empty."""
        if self.top is None:
            return None
        node = self.top
        self.top = node.next
        node.next = None
        return node.value

    def peek(self):
        """Return the top value without removing it, or None if empty."""
        return None if self.top is None else self.top.value

    def print_stack(self):
        """Print the stack from top to bottom."""
        current = self.top
        if current is None:
            print("<empty stack>")
            return
        idx = 0
        while current:
            print(f"[{idx}] {current.value}")
            current = current.next
            idx += 1

def run_undo_redo():
    # Create instances of the Stack class for undo and redo
    undo_stack = Stack()
    redo_stack = Stack()

    while True:
        print("\n--- Undo/Redo Manager ---")
        print("1. Perform action")
        print("2. Undo")
        print("3. Redo")
        print("4. View Undo Stack")
        print("5. View Redo Stack")
        print("6. Exit")
        choice = input("Select an option: ")

        if choice == "1":
            action = input("Describe the action (e.g., Insert 'a'): ")
            # Push the action onto the undo stack and clear the redo stack
            undo_stack.push(action)
            # clear redo stack
            redo_stack = Stack()
            print(f"Action performed: {action}")
        elif choice == "2":
            # Pop an action from the undo stack and push it onto the redo stack
            val = undo_stack.pop()
            if val is None:
                print("No actions to undo")
            else:
                redo_stack.push(val)
                print(f"Undone: {val}")
            

        elif choice == "3":
            # Pop an action from the redo stack and push it onto the undo stack
            val = redo_stack.pop()
            if val is None:
                print("No actions to redo")
            else:
                undo_stack.push(val)
                print(f"Redone: {val}")


        elif choice == "4":
            # Print the undo stack
            print("\nUndo Stack:")
            undo_stack.print_stack()

        elif choice == "5":
            # Print the redo stack
            print("\nRedo Stack:")
            redo_stack.print_stack()
        elif choice == "6":
            print("Exiting Undo/Redo Manager.")
            break
        else:
            print("Invalid option.")

if __name__ == "__main__":
    run_undo_redo()