from collections import deque
class FrontMiddleBackQueue:

    def __init__(self):
        self.q = deque()

    def pushFront(self, val: int) -> None:
        self.q.appendleft(val)

    def pushMiddle(self, val: int) -> None:
        self.q.insert(len(self.q) // 2, val)

    def pushBack(self, val: int) -> None:
        self.q.append(val)

    def popFront(self) -> int:
        return self.q.popleft() if self.q else -1

    def popMiddle(self) -> int:
        if not self.q:
            return -1

        index = (len(self.q) - 1) // 2
        val = self.q[index]
        del self.q[index]

        return val

    def popBack(self) -> int:
        return self.q.pop() if self.q else -1
        


# Your FrontMiddleBackQueue object will be instantiated and called as such:
# obj = FrontMiddleBackQueue()
# obj.pushFront(val)
# obj.pushMiddle(val)
# obj.pushBack(val)
# param_4 = obj.popFront()
# param_5 = obj.popMiddle()
# param_6 = obj.popBack()