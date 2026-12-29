class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        
        candidate = nums[0]
        votes = 0

        for x in nums:
            if votes == 0:
                candidate = x

            if x == candidate:
                votes += 1
            
            else:
                votes -= 1
        return candidate