class Node:
    def __init__(self, key, value) -> None:
        self.key = key
        self.value = value
        self.next = None
        self.prev = None

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.map = {}
        self.head = Node(None, None)
        self.tail = Node(None, None)
        self.head.next = self.tail
        self.tail.prev = self.head

    def remove(self, node):
        node.next.prev = node.prev
        node.prev.next = node.next

    def append(self, node):
        last = self.tail.prev

        node.next = self.tail
        node.prev = last
        last.next = node
        self.tail.prev = node

    def get(self, key: int) -> int:
        if key in self.map:
            node = self.map[key]
            self.remove(node)
            self.append(node)
            return node.value

        return -1

    def put(self, key: int, value: int) -> None:
        if key in self.map:
            node = self.map[key]
            node.value = value
            self.remove(node)
            self.append(node)
            return

        node = Node(key, value)
        self.append(node)
        self.map[key] = node

        if len(self.map) > self.capacity:
            oldest = self.head.next
            self.remove(oldest)
            del self.map[oldest.key]
