class MyCircularQueue:
    # In a circular queue, an element is removed from the front, and the front moves to the next element,
    # so the rear is now the position before front

    def __init__(self, k: int):
        self.items = [None] * k     # fixed size array
        self.capacity = k
        self.front = 0              # index of front item
        self.count = 0              # count of elements stored        

    def enQueue(self, value: int) -> bool:
        if self.isFull():
            return False

        # 1. Find next free slot
        # self.front + self.count is always going to return the next available slot
        # % self.capacity manages the case when (front + count) return a value greater than the capacity of array
        # This wraps the value in inside the array in the next available slot
        rear = (self.front + self.count) % self.capacity

        # 2. Add value to next available slot and increment
        self.items[rear] = value    
        self.count += 1

        return True
        

    def deQueue(self) -> bool:
        if self.isEmpty():
            return False

        # Moves front one position after
        # % self.capacity manages wrapping if (self.front + 1) is greater than the size of array
        self.front = (self.front + 1) % self.capacity
        self.count -= 1

        return True

    def Front(self) -> int:
        if self.isEmpty():
            return -1

        return self.items[self.front]

    def Rear(self) -> int:
        if self.isEmpty():
            return -1

        rear = (self.front + self.count - 1) % self.capacity
        return self.items[rear]

    def isEmpty(self) -> bool:
        return self.count == 0  # returns True if count == 0

    def isFull(self) -> bool:
        return self.count == self.capacity  


# Your MyCircularQueue object will be instantiated and called as such:
# obj = MyCircularQueue(k)
# param_1 = obj.enQueue(value)
# param_2 = obj.deQueue()
# param_3 = obj.Front()
# param_4 = obj.Rear()
# param_5 = obj.isEmpty()
# param_6 = obj.isFull()