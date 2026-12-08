class Twitter:

    def __init__(self):
        self.heap = []
        self.q = deque()
        self.counter = 0
        self.follows = dict()

    def postTweet(self, userId: int, tweetId: int) -> None:
        heapq.heappush(self.heap, (self.counter - 1, userId, tweetId))
        self.counter-=1

    def getNewsFeed(self, userId: int) -> list[int]:
        count = 0
        ret = []
        while self.heap and count != 10:
            x = heapq.heappop(self.heap)
            if x[1]==userId or (userId in self.follows and x[1] in self.follows[userId]):
                count+=1
                ret.append(x[2])
            self.q.append(x)
        while self.q:
            self.heap.append(self.q.popleft())
        heapq.heapify(self.heap)
        return ret


    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId not in self.follows:
            self.follows[followerId] = {followeeId}
        else:
            self.follows[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followerId in self.follows:
            self.follows[followerId].discard(followeeId)