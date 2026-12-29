class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        for x in nums:
            count[x] = count.get(x,0) + 1
        
        buckets = []
        for i in range(len(nums)+1):
            buckets.append([])

        for num in count:
            buckets[count[num]].append(num)
        
        res = []
        for c in range(len(nums),0 ,-1):
            for num in buckets[c]:
                res.append(num)
                if len(res) == k:
                    return res
        return res