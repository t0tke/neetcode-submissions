class TimeMap:

    def __init__(self):
        self.hashMap=dict()


    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.hashMap:
            self.hashMap[key]=[]
            self.hashMap[key].append((timestamp, value))
        else :
            self.hashMap[key].append((timestamp, value))


    def get(self, key: str, timestamp: int) -> str:
        if self.hashMap.get(key, None) is not None:
            left=0;right=len(self.hashMap[key])-1;minn=-1
            while left<=right:
                mid=(left+right)//2

                if self.hashMap[key][mid][0] == timestamp: return self.hashMap[key][mid][1]
                elif self.hashMap[key][mid][0] > timestamp:
                    right=mid-1
                else:
                    left=mid+1
                    if self.hashMap[key][mid][0] < timestamp: minn=mid
            if minn!=-1: return self.hashMap[key][minn][1]
        return ""
