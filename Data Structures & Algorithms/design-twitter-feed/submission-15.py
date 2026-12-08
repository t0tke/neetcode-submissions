import heapq

class Twitter:

    def __init__(self):
        self.tweets = dict()
        self.counter = 0
        self.follows = dict()

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.counter -= 1

        if userId not in self.tweets:
            self.tweets[userId] = []

        self.tweets[userId].append((self.counter, tweetId))

    def getNewsFeed(self, userId: int) -> list[int]:
        heap = []
        ret = []

        users = self.follows.get(userId, set()) | {userId} #UNIJA

        for user in users:
            if user in self.tweets:
                i = len(self.tweets[user]) - 1
                time, tweetId = self.tweets[user][i]

                heap.append((time, tweetId, user, i))

        heapq.heapify(heap)

        while heap and len(ret) < 10:
            time, tweetId, user, i = heapq.heappop(heap)
            ret.append(tweetId)

            if i > 0:
                i -= 1
                time, tweetId = self.tweets[user][i]

                heapq.heappush(heap, (time, tweetId, user, i))

        return ret

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId not in self.follows:
            self.follows[followerId] = {followeeId}
        else:
            self.follows[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followerId in self.follows:
            self.follows[followerId].discard(followeeId)