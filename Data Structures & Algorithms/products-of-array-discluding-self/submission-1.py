class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n=len(nums)
        p=[1]*n
        p[0]=nums[0]
        for x in range(1,len(nums)):
            p[x] = (nums[x]*p[x-1])
        s=[1]*n
        s[-1]=nums[-1]
        for i in range(len(nums)-2,-1,-1):
            s[i]=nums[i]*s[i+1]
        ans = [1]*n
        for i in range(n):
            if i==0:
                ans[i] = s[1]
            elif i==n-1:
                ans[i] = p[n-2]
            else:
                ans[i] = p[i-1]*s[i+1]
        return ans