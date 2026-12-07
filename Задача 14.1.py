from collections import deque


class Stack:
    def __init__(self):
        self._items = []

    def push(self, value):
        self._items.append(value)

    def pop(self):
        if not self._items:
            raise IndexError("pop з порожнього стеку")
        return self._items.pop()

    def peek(self):
        if not self._items:
            raise IndexError("peek порожнього стеку")
        return self._items[-1]

    def is_empty(self):
        return not self._items

    def __len__(self):
        return len(self._items)

    def __str__(self):
        return f"Stack({self._items})"


class Queue:
    def __init__(self):
        self._items = deque()

    def enqueue(self, value):
        self._items.append(value)

    def dequeue(self):
        if not self._items:
            raise IndexError("dequeue з порожньої черги")
        return self._items.popleft()

    def front(self):
        if not self._items:
            raise IndexError("front порожньої черги")
        return self._items[0]

    def is_empty(self):
        return not self._items

    def __len__(self):
        return len(self._items)

    def __str__(self):
        return f"Queue({list(self._items)})"


stack = Stack()
assert stack.is_empty()
stack.push(1)
stack.push(2)
stack.push(3)
assert stack.pop() == 3
assert stack.peek() == 2
assert len(stack) == 2

queue = Queue()
assert queue.is_empty()
queue.enqueue(1)
queue.enqueue(2)
queue.enqueue(3)
assert queue.dequeue() == 1
assert queue.front() == 2
assert len(queue) == 2

for empty_call in (Stack().pop, Stack().peek, Queue().dequeue, Queue().front):
    try:
        empty_call()
    except IndexError:
        continue
    raise AssertionError("очікувалась IndexError")

items = input("Введіть елементи через пробіл: ").split()

stack = Stack()
queue = Queue()
for item in items:
    stack.push(item)
    queue.enqueue(item)

print(f"Стек після додавання:  {stack}")
print(f"Черга після додавання: {queue}")

print("Вилучення зі стеку (LIFO): ", end="")
popped = []
while not stack.is_empty():
    popped.append(stack.pop())
print(" ".join(popped))

print("Вилучення з черги (FIFO):  ", end="")
dequeued = []
while not queue.is_empty():
    dequeued.append(queue.dequeue())
print(" ".join(dequeued))7