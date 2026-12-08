class Solution:
    def getTime(self, target:int,position:int, speed:int) -> float:
        return (target-position)/speed
    
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        positions=[[] for i in range(len(position))]
        for i in range(len(position)):
            positions[i]=[position[i],speed[i]]
        positions.sort(key=lambda x:x[0])
        fleet=len(positions)
        time= self.getTime(target, positions[-1][0], positions[-1][1])
        for i in range(len(positions)-2,-1,-1):
            if self.getTime(target, positions[i][0], positions[i][1])<=time:
                fleet-=1
            else: time= self.getTime(target, positions[i][0], positions[i][1])
        return fleet