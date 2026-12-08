class MinStack:

    def __init__(self):
        self.stack = []
        self.minimum = 0

    def push(self, val: int) -> None:
        if not self.stack:
            self.stack.append(0)
            self.minimum = val
        else:
            self.stack.append(val - self.minimum)

            if val < self.minimum:
                self.minimum = val

    def pop(self) -> None:
        difference = self.stack.pop()

        if difference < 0:
            self.minimum -= difference

    def top(self) -> int:
        difference = self.stack[-1]

        if difference < 0:
            return self.minimum

        return self.minimum + difference

    def getMin(self) -> int:
        return self.minimum