# Import the Node class you created in node.py
from node import Node

# Implement your Queue class here
class Queue:
    """A simple FIFO queue implemented with Node objects.

    Attributes:
        front: Node at the front of the queue (dequeue from here)
        rear: Node at the rear of the queue (enqueue here)
    """

    def __init__(self):
        self.front = None
        self.rear = None

    def enqueue(self, value):
        """Add value to the end of the queue."""
        node = Node(value)
        if self.rear is None:
            # empty queue
            self.front = self.rear = node
        else:
            self.rear.next = node
            self.rear = node

    def dequeue(self):
        """Remove and return the value at the front of the queue. Return None if empty."""
        if self.front is None:
            return None
        node = self.front
        self.front = node.next
        if self.front is None:
            # queue became empty
            self.rear = None
        node.next = None
        return node.value

    def peek(self):
        """Return the value at the front without removing it, or None if empty."""
        return None if self.front is None else self.front.value

    def print_queue(self):
        """Print all values from front to rear."""
        if self.front is None:
            print("<no customers waiting>")
            return
        idx = 0
        current = self.front
        while current:
            print(f"[{idx}] {current.value}")
            current = current.next
            idx += 1
    


def run_help_desk():
    # Create an instance of the Queue class
    queue = Queue()
    

    while True:
        print("\n--- Help Desk Ticketing System ---")
        print("1. Add customer")
        print("2. Help next customer")
        print("3. View next customer")
        print("4. View all waiting customers")
        print("5. Exit")
        choice = input("Select an option: ")

        if choice == "1":
            name = input("Enter customer name: ")
            # Add the customer to the queue
            queue.enqueue(name)

            print(f"{name} added to the queue.")
        elif choice == "2":
            # Help the next customer in the queue and return message that they were helped
            val = queue.dequeue()
            if val is None:
                print("No customers to help.")
            else:
                print(f"{val} has been helped.")


        elif choice == "3":
            # Peek at the next customer in the queue and return their name
            val = queue.peek()
            if val is None:
                print("No customers waiting.")
            else:
                print(f"Next customer: {val}")


        elif choice == "4":
            # Print all customers in the queue
            print("\nWaiting customers:")
            queue.print_queue()

        elif choice == "5":
            print("Exiting Help Desk System.")
            break
        else:
            print("Invalid option.")

if __name__ == "__main__":
    run_help_desk()
