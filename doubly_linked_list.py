# Program 6A: Doubly Linked List (DLL)

class DNode:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None

class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def insert_begin(self, data):
        new_node = DNode(data)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
            return
        new_node.next = self.head
        self.head.prev = new_node
        self.head = new_node

    def insert_end(self, data):
        new_node = DNode(data)
        if self.tail is None:
            self.head = new_node
            self.tail = new_node
            return
        self.tail.next = new_node
        new_node.prev = self.tail
        self.tail = new_node

    def insert_pos(self, data, pos):
        if pos < 1:
            raise Exception("Position must be >= 1")
        if pos == 1:
            self.insert_begin(data)
            return
        if self.head is None:
            raise Exception("Position out of range")
        cur = self.head
        count = 1
        while count < pos - 1 and cur.next is not None:
            cur = cur.next
            count += 1
        if count != pos - 1:
            raise Exception("Position out of range")
        if cur is self.tail:
            self.insert_end(data)
            return
        new_node = DNode(data)
        right = cur.next
        new_node.prev = cur
        new_node.next = right
        cur.next = new_node
        right.prev = new_node

    def delete(self, key):
        if self.head is None:
            raise Exception("DLL is empty")
        cur = self.head
        while cur is not None and cur.data != key:
            cur = cur.next
        if cur is None:
            raise Exception("Element not found")
        if cur.prev is not None:
            cur.prev.next = cur.next
        else:
            self.head = cur.next
        if cur.next is not None:
            cur.next.prev = cur.prev
        else:
            self.tail = cur.prev

    def display_forward(self):
        if self.head is None:
            print("FWD: List is empty")
            return
        cur = self.head
        line = ""
        while cur is not None:
            line = line + str(cur.data) + " <-> "
            cur = cur.next
        print("FWD: " + line + "None")

    def display_backward(self):
        if self.tail is None:
            print("BWD: List is empty")
            return
        cur = self.tail
        line = ""
        while cur is not None:
            line = line + str(cur.data) + " <-> "
            cur = cur.prev
        print("BWD: " + line + "None")

# Main program testing ALL operations & delete cases
dll = DoublyLinkedList()
dll.insert_end(20)
dll.insert_begin(10)
dll.insert_end(40)
dll.insert_pos(30, 3)
dll.display_forward()
dll.display_backward()
dll.delete(10)
dll.display_forward()
dll.delete(40)
dll.display_forward()
dll.delete(20)
dll.display_forward()
dll.delete(30)
dll.display_forward()
dll.display_backward()
