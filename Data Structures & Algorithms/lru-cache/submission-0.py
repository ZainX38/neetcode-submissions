class Node():
    def __init__(self, key, value) -> None:
        self.key = key
        self.value = value
        self.prev = None
        self.next = None


class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.map = {}
        self.head = Node(None, None)
        self.tail = Node(None, None)
        self.head.next = self.tail
        self.tail.prev = self.head

    def _remove(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev

    def _append(self, node):
        last = self.tail.prev

        node.prev = last
        node.next = self.tail
        last.next = node
        self.tail.prev = node

    def get(self, key: int) -> int:
        if key not in self.map:
            return -1

        node = self.map[key]
        self._remove(node)
        self._append(node)

        return node.value        

    def put(self, key: int, value: int) -> None:
        # CASE 1: key already exists - update hash map and mark as newest
        if key in self.map:
            node = self.map[key]
            node.value = value

            self._remove(node)
            self._append(node)

            return

        # CASE 2: key does not exist - create and mark as newest
        node = Node(key, value)
        self.map[key] = node
        self._append(node)

        # CASE 3: map is bigger than capacity - remove least recently used one (first node)
        if len(self.map) > self.capacity:
            first_node = self.head.next
            self._remove(first_node)

            del self.map[first_node.key]
