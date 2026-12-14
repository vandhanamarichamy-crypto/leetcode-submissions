class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        seen = {}
        ki = []
        for i in nums:
            if i in seen:
                seen[i]+=1
            else:
                seen[i] = 1

        so = sorted(seen.items(),key = lambda x: x[1], reverse = True )
        for i in range(k):
            ki.append(so[i][0])
        return ki