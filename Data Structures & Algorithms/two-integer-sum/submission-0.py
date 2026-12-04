from collections import defaultdict
class Solution:
    def twoSum(self, nums: List[int], t: int) -> List[int]:
        d=defaultdict()
        for i in range(len(nums)):
            if t-nums[i] in d:
                return sorted([i,d[t-nums[i]]])
            else :
                d[nums[i]]=i
        return [0,0]
