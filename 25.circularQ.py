class myQueue:

    def __init__(self, n):
        self.capacity = n
        self.que = [0] * n
        self.rear = 0
        self.front = 0
        self.size = 0

    def isEmpty(self):
        return self.size == 0

    def isFull(self):
        return self.size == self.capacity

    def enqueue(self, x):
        if self.isFull():
            return False
        self.que[self.rear] = x
        self.rear = (self.rear + 1) % self.capacity
        self.size += 1
        return True

    def dequeue(self):
        if self.isEmpty():
            return False
        self.front = (self.front + 1) % self.capacity
        self.size -= 1
        return True

    def get_front(self):
        if self.isEmpty():
            return False
        return self.que[self.front]

    def get_rear(self):
        if self.isEmpty():
            return False
        return self.que[self.rear]


ob = myQueue(5)
ob.enqueue(10)
ob.enqueue(20)
ob.enqueue(30)
print(ob.get_front())
print(ob.get_rear())
print(ob.dequeue())
print(ob.get_front())
