# Program 6B: Circularly Linked List (CLL)

class CNode:
    def __init__(self, data):
        self.data = data
        self.next = None

class CircularLinkedList:
    def __init__(self):
        self.head = None

    def insert_begin(self, data):
        new_node = CNode(data)
        if self.head is None:
            self.head = new_node
            new_node.next = new_node
            return
        cur = self.head
        while cur.next is not self.head:
            cur = cur.next
        new_node.next = self.head
        cur.next = new_node
        self.head = new_node

    def insert_end(self, data):
        new_node = CNode(data)
        if self.head is None:
            self.head = new_node
            new_node.next = new_node
            return
        cur = self.head
        while cur.next is not self.head:
            cur = cur.next
        cur.next = new_node
        new_node.next = self.head

    def delete(self, key):
        if self.head is None:
            raise Exception("CLL is empty")
        if self.head.data == key and self.head.next is self.head:
            self.head = None
            return
        if self.head.data == key:
            cur = self.head
            while cur.next is not self.head:
                cur = cur.next
            cur.next = self.head.next
            self.head = self.head.next
            return
        prev = self.head
        cur = self.head.next
        while cur is not self.head:
            if cur.data == key:
                prev.next = cur.next
                return
            prev = cur
            cur = cur.next
        raise Exception("Element not found")

    def display(self):
        if self.head is None:
            print("CLL is empty")
            return
        cur = self.head
        line = ""
        while True:
            line = line + str(cur.data) + " -> "
            cur = cur.next
            if cur is self.head:
                break
        print(line + "(back to " + str(self.head.data) + ")")

# Main program testing EVERY case (empty, single, head, middle, last!)
cll = CircularLinkedList()
cll.display()
cll.insert_end(20)
cll.display()
cll.insert_begin(10)
cll.insert_end(30)
cll.insert_end(40)
cll.display()
cll.delete(10)
cll.display()
cll.delete(30)
cll.display()
cll.delete(40)
cll.display()
cll.delete(20)
cll.display()
