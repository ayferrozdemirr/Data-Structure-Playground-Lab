class Stack:
    def __init__(self):
        self._items = []

    def is_empty(self):
        return len(self._items) == 0

    def push(self, item):
        self._items.append(item)

    def pop(self):
        if self.is_empty():
            raise IndexError("Boş stack üzerinden pop yapılamaz.")
        return self._items.pop()

    def peek(self):
        if self.is_empty():
            raise IndexError("Stack boş.")
        return self._items[-1]

    def search(self, target):
        for index, item in enumerate(reversed(self._items), start=1):
            if item == target:
                return index
        return -1

    def size(self):
        return len(self._items)

    def __str__(self):
        return f"Stack(alt -> üst): {self._items}"


if __name__ == "__main__":
    s = Stack()
    s.push(10)
    s.push(20)
    s.push(30)
    print(s)
    print("En üstteki (peek):", s.peek())
    print("20'nin üstten sırası:", s.search(20))
    print("Çıkarılan (pop):", s.pop())
    print(s)