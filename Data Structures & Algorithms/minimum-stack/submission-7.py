class MinStack:

    def __init__(self):
        self.len=-1
        self.stack=dict()

    def push(self, val: int) -> None:
        self.len+=1
        if self.len==0: self.stack[self.len]=[val,val]
        else: self.stack[self.len]=[val,min(val,self.stack[self.len-1][1])]

    def pop(self) -> None:
        del self.stack[self.len]
        self.len-=1

    def top(self) -> int:
        return self.stack[self.len][0]

    def getMin(self) -> int:
        return self.stack[self.len][1]