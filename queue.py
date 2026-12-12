class _Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class Queue:
    def __init__(self):
        self.front = None
        self.rear = None
        self._size = 0

    def is_empty(self):
        return self.front is None

    def enqueue(self, item):
        new_node = _Node(item)
        if self.is_empty():
            self.front = self.rear = new_node
        else:
            self.rear.next = new_node
            self.rear = new_node
        self._size += 1

    def dequeue(self):
        if self.is_empty():
            raise IndexError("Boş kuyruktan dequeue yapılamaz.")
        removed_data = self.front.data
        self.front = self.front.next
        if self.front is None:
            self.rear = None
        self._size -= 1
        return removed_data

    def peek(self):
            if self.is_empty():
            raise IndexError("Kuyruk boş.")
        return self.front.data

    def search(self, target):
        current = self.front
        index = 0
        while current:
            if current.data == target:
                return index
            current = current.next
            index += 1
        return -1

    def size(self):
        return self._size

    def __str__(self):
        elements = []
        current = self.front
        while current:
            elements.append(str(current.data))
            current = current.next
        return f"Queue(ön -> arka): [{' -> '.join(elements)}]"


if __name__ == "__main__":
    q = Queue()
    q.enqueue("Görev 1")
    q.enqueue("Görev 2")
    q.enqueue("Görev 3")
    print(q)
    print("Sıradaki (peek):", q.peek())
    print("'Görev 2' indeksi:", q.search("Görev 2"))
    print("İşlenen (dequeue):", q.dequeue())
    print(q)