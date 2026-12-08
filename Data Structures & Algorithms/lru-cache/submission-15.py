class Node:
    def __init__(self, val: int = 0, key=0, prev = None, next = None) -> None:
        self.val = val
        self.prev = prev
        self.next = next
        self.key=key

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity=capacity
        self.dummy=Node(-1,-1)
        self.head=self.dummy
        self.tail=self.dummy
        self.count=0
        self.map=dict()

    def get(self, key: int) -> int:
        if key in self.map:
            if self.map[key] == self.tail: pass
            else:
                self.map[key].prev.next = self.map[key].next
                self.map[key].next.prev=self.map[key].prev
                self.tail.next = self.map[key]
                self.map[key].prev = self.tail
                self.map[key].next = None
                self.tail = self.map[key]
            return self.map[key].val
        else:
            return -1

    def put(self, key: int, value: int) -> None:
        if key in self.map:
            if self.map[key] == self.tail: pass
            else:
                self.map[key].prev.next = self.map[key].next
                self.map[key].next.prev=self.map[key].prev
                self.tail.next = self.map[key]
                self.map[key].prev = self.tail
                self.map[key].next = None
                self.tail = self.map[key]
            self.map[key].val=value
        else:
            if self.count == self.capacity:
                out=self.head.next
                self.head.next=self.head.next.next
                if self.head.next: self.head.next.prev=self.head
                if self.tail==out: self.tail=self.head
                del self.map[out.key]
            else:
                self.count += 1
            new=Node(value,key,self.tail,None)
            self.tail.next=new
            self.tail=self.tail.next
            self.map[key]=new