class Node:
    # I am going to use a doubly linked list because when inserting, data has to be
    # moved to the end, which means removing from the middle.
    # removing needs the previous node, and in a doubly I can see the previous one, 
    # while in a singly I can't. So in a doubly is O(1) but singly O(n) as walks from head

    def __init__(self, key, value) -> None:
        self.key = key
        self.value = value
        self.next = None
        self.prev = None
        


class LRUCache:
    # use hashmap because it gives O(1) for get and put
    # the problem is when the cache is full, the least recently used key has to be evicted
    # to find the least recently used key, you would need to go through every single one
    # until you find the smallest time, so eviction becomes O(n)
    # Instead use linked list because head.next always gives oldest value

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.map = {}   # key --> node
        self.head = Node(None, None)
        self.tail = Node(None, None)
        self.head.next = self.tail
        self.tail.prev = self.head

    def remove(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev

    def append(self, node):
        last = self.tail.prev

        node.next = self.tail
        node.prev = last
        self.tail.prev = node
        last.next = node        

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
        self.map[key] = node
        self.append(node)

        if len(self.map) > self.capacity:
            oldest = self.head.next
            self.remove(oldest)
            del self.map[oldest.key]
