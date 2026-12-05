class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        def bs(l,h,t):
            
            while l<=h:
                m=(l+h)//2
                if nums[m] == t:
                    return m
                elif nums[m]>t:
                    h=m-1
                else:
                    l=m+1
            return -1

        for i in range(len(nums)):
            j=bs(i+1,len(nums)-1,target-nums[i])
            if j!=-1:
                return [i+1,j+1]
        return [0,0]
