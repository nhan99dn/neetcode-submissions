from collections import deque
class MinStack:

    def __init__(self):
        self.st = []
        self.mst = deque([])

    def push(self, val: int) -> None:
        self.st.append(val)
        if len(self.mst) == 0:
            self.mst.appendleft(val)
        else:
            if len(self.mst) > 0 and val <= self.mst[0]:
                self.mst.appendleft(val)

    def pop(self) -> None:
        popVal = self.st.pop()
        if popVal == self.mst[0]:
            self.mst.popleft()

    def top(self) -> int:
        return self.st[-1]

    def getMin(self) -> int:
        return self.mst[0]
        
