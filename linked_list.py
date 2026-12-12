class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def is_empty(self):
        return self.head is None

    def insert_head(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def insert_tail(self, data):
        new_node = Node(data)
        if self.is_empty():
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    def delete(self, target):
        if self.is_empty():
            return False

        if self.head.data == target:
            self.head = self.head.next
            return True

        current = self.head
        while current.next:
            if current.next.data == target:
                current.next = current.next.next
                return True
            current = current.next
        return False

    def search(self, target):
        current = self.head
        index = 0
        while current:
            if current.data == target:
                return index
            current = current.next
            index += 1
        return -1

    def __str__(self):
        nodes = []
        current = self.head
        while current:
            nodes.append(str(current.data))
            current = current.next
        return " -> ".join(nodes) + " -> None"


if __name__ == "__main__":
    ll = LinkedList()
    ll.insert_tail(10)
    ll.insert_tail(20)
    ll.insert_head(5)
    ll.insert_tail(30)
    print("Liste:", ll)
    print("20'nin indeksi:", ll.search(20))
    ll.delete(20)
    print("20 silindikten sonra:", ll)