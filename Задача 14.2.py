class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None
        self._size = 0

    def append(self, value):
        node = Node(value)
        if self.head is None:
            self.head = node
        else:
            current = self.head
            while current.next is not None:
                current = current.next
            current.next = node
        self._size += 1

    def pop(self):
        if self.head is None:
            raise IndexError("pop з порожнього списку")
        if self.head.next is None:
            value = self.head.value
            self.head = None
        else:
            current = self.head
            while current.next.next is not None:
                current = current.next
            value = current.next.value
            current.next = None
        self._size -= 1
        return value

    def to_list(self):
        result = []
        current = self.head
        while current is not None:
            result.append(current.value)
            current = current.next
        return result

    def __len__(self):
        return self._size

    def __str__(self):
        parts = [str(value) for value in self.to_list()]
        return " -> ".join(parts + ["None"])


linked = LinkedList()
assert len(linked) == 0
assert linked.to_list() == []
assert str(linked) == "None"
linked.append(1)
linked.append(2)
linked.append(3)
assert linked.to_list() == [1, 2, 3]
assert str(linked) == "1 -> 2 -> 3 -> None"
assert len(linked) == 3
assert linked.pop() == 3
assert linked.pop() == 2
assert linked.pop() == 1
assert len(linked) == 0
try:
    linked.pop()
except IndexError:
    pass
else:
    raise AssertionError("очікувалась IndexError")

items = input("Введіть елементи через пробіл: ").split()

linked = LinkedList()
for item in items:
    linked.append(item)

print(f"Список: {linked}")
print(f"Довжина: {len(linked)}")
print(f"У вигляді list: {linked.to_list()}")

if len(linked) > 0:
    print(f"pop() -> {linked.pop()}")
    print(f"Список після pop: {linked}")
    print(f"Довжина після pop: {len(linked)}")