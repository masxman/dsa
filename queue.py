class LinearQueue:
    def __init__(self, c):
        self.capacity = c
        self.queue = [None] * c
        self.front = -1
        self.rear = -1

    def isEmpty(self):
        return self.front == -1 or self.front > self.rear

    def isFull(self):
        # Reports full when rear reaches C-1, even if front cells are freed
        return self.rear == self.capacity - 1

    def enqueue(self, x):
        if self.isFull():
            print("Overflow Error: Linear Queue is full! (Wasted space cannot be reused)")
            return
        if self.front == -1:
            self.front = 0
        self.rear += 1
        self.queue[self.rear] = x
        print(f"Enqueued {x} into Linear Queue.")

    def dequeue(self):
        if self.isEmpty():
            print("Underflow Error: Linear Queue is empty!")
            return None
        val = self.queue[self.front]
        self.queue[self.front] = None
        self.front += 1
        print(f"Dequeued {val} from Linear Queue.")
        return val

    def peek(self):
        if self.isEmpty():
            print("Underflow Error: Linear Queue is empty!")
            return None
        print(f"Front element: {self.queue[self.front]}")
        return self.queue[self.front]

    def display(self):
        print(f"Array: {self.queue} | front={self.front}, rear={self.rear}")


class CircularQueue:
    def __init__(self, c):
        self.capacity = c
        self.queue = [None] * c
        self.front = 0
        self.rear = -1
        self.count = 0

    def isEmpty(self):
        return self.count == 0

    def isFull(self):
        return self.count == self.capacity

    def enqueue(self, x):
        if self.isFull():
            print("Overflow Error: Circular Queue is completely full!")
            return
        self.rear = (self.rear + 1) % self.capacity
        self.queue[self.rear] = x
        self.count += 1
        print(f"Enqueued {x} into Circular Queue.")

    def dequeue(self):
        if self.isEmpty():
            print("Underflow Error: Circular Queue is empty!")
            return None
        val = self.queue[self.front]
        self.queue[self.front] = None
        self.front = (self.front + 1) % self.capacity
        self.count -= 1
        print(f"Dequeued {val} from Circular Queue.")
        return val

    def peek(self):
        if self.isEmpty():
            print("Underflow Error: Circular Queue is empty!")
            return None
        print(f"Front element: {self.queue[self.front]}")
        return self.queue[self.front]

    def display(self):
        print(f"Array: {self.queue} | front={self.front}, rear={self.rear}, count={self.count}")


# --- Main Driver Code using match-case ---
def main():
    c = int(input("Enter the capacity (C) of the queues: "))
    print("\nChoose Queue Type:")
    print("1. Linear Queue")
    print("2. Circular Queue")
    q_type = input("Enter choice (1 or 2): ")

    match q_type:
        case '1':
            q = LinearQueue(c)
            name = "Linear Queue"
        case '2':
            q = CircularQueue(c)
            name = "Circular Queue"
        case _:
            print("Invalid queue type! Defaulting to Circular Queue.")
            q = CircularQueue(c)
            name = "Circular Queue"

    print(f"\n--- {name} Initialized (Capacity = {c}) ---")

    while True:
        print("\nOperations: 1.Enqueue  2.Dequeue  3.Peek  4.isEmpty  5.isFull  6.Display  7.Exit")
        choice = input("Select operation: ")

        match choice:
            case '1':
                val = input("Enter value to enqueue: ")
                q.enqueue(val)
            case '2':
                q.dequeue()
            case '3':
                q.peek()
            case '4':
                print("isEmpty:", q.isEmpty())
            case '5':
                print("isFull:", q.isFull())
            case '6':
                q.display()
            case '7':
                print("Exiting program.")
                break
            case _:
                print("Invalid choice! Try again.")

if __name__ == "__main__":
    main()
