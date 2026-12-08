class MyCircularDeque:

    def __init__(self, k: int):
        self.count = 0
        self.size = k
        self.rear = 0
        self.front = 0
        self.queue = [0] * k


    def insertFront(self, value: int) -> bool:
        if self.isFull():
            return False

        self.front = (self.front - 1) % self.size
        self.queue[self.front] = value

        if self.count == 0:
            self.rear = self.front

        self.count += 1
        return True

    def insertLast(self, value: int) -> bool:
        if self.isFull():
            return False

        self.rear = (self.rear + 1) % self.size
        self.queue[self.rear] = value

        if self.count == 0:
            self.front = self.rear

        self.count += 1
        return True

    def deleteFront(self) -> bool:
        if self.isEmpty():
            return False

        self.front = (self.front + 1) % self.size
        self.count -= 1
        return True

    def deleteLast(self) -> bool:
        if self.isEmpty():
            return False

        self.rear = (self.rear - 1) % self.size
        self.count -= 1
        return True

    def getFront(self) -> int:
        if self.isEmpty():
            return -1
        return self.queue[self.front]

    def getRear(self) -> int:
        if self.isEmpty():
            return -1
        return self.queue[self.rear]

    def isEmpty(self) -> bool:
        return self.count == 0

    def isFull(self) -> bool:
        return self.count == self.size
        


# Your MyCircularDeque object will be instantiated and called as such:
# obj = MyCircularDeque(k)
# param_1 = obj.insertFront(value)
# param_2 = obj.insertLast(value)
# param_3 = obj.deleteFront()
# param_4 = obj.deleteLast()
# param_5 = obj.getFront()
# param_6 = obj.getRear()
# param_7 = obj.isEmpty()
# param_8 = obj.isFull()