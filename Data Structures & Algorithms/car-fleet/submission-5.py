class Solution:
    def getTime(self, target, position, speed):
        return (target - position) / speed

    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        positions = []

        for i in range(len(position)):
            positions.append([position[i], speed[i]])

        positions.sort(key=lambda x: x[0])

        fleet = len(positions)

        time = self.getTime(target, positions[-1][0], positions[-1][1])

        for i in range(len(positions) - 2, -1, -1):
            currentTime = self.getTime(target, positions[i][0], positions[i][1])

            if currentTime <= time:
                fleet -= 1
            else:
                time = currentTime

        return fleet