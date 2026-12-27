class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand) % groupSize != 0:
            return False

        count = Counter(hand)

        for num in sorted(count):
            if count[num] > 0:
                k = count[num]

                for i in range(num, num + groupSize):
                    if count[i] < k:
                        return False

                    count[i] -= k

        return True