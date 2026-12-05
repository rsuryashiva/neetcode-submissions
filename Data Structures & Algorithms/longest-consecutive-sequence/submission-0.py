from collections import Counter
class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        d=Counter(nums)
        ans =0
        for i,j in d.items():
            if j!=0:
                d[i]=0
                k=i+1
                t=1
                while k in d:
                    t+=1
                    d[k]=0
                    k+=1
                ans = t if t>ans else ans
        return ans

        