class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        def findKey(d:dict,min_val:int)->int:
            for k,v in d.items():
                if v==min_val: return k
            else: return -1

        all_ell = dict()
        all_max = dict()
        for x in nums:
            if x not in all_ell:
                all_ell[x] = 1
                if len(all_max)<k:
                    all_max[x] = 1
            else:
                all_ell[x] += 1
                if x in all_max:
                    all_max[x] += 1
                else:
                    min_val=min(all_max.values())
                    if all_ell[x]>min_val:
                        del all_max[findKey(all_max,min_val)]
                        all_max[x]=all_ell[x]
        return list(all_max.keys())