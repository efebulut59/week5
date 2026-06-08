class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def add_front(self, new):
        if self.head is None:
            self.head = new
            self.tail = new
        else:
            new.next = self.head
            self.head = new

    def add_tail(self, new):
        if self.tail is None:
            self.head = new
            self.tail = new
        else:
            self.tail.next = new
            self.tail = new

    def add_between(self):
        pass 
    def traverse(self):
        temp = self.head
        while temp is not None:
            print(temp.data)
            temp = temp.next


ll = LinkedList()
n1 = Node("Türkiye")
n2 = Node("Azerbaycan")
n3 = Node("Kıbrıs")
n4 = Node("Türkmenistan")

ll.add_front(n1)
ll.add_tail(n2)
ll.add_tail(n3)
ll.add_front(n4)

ll.traverse()


