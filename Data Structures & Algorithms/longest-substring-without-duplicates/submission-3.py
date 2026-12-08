from collections import defaultdict
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        n=len(s)
        d=defaultdict()
        l=0
        res=0
        for r in range(n):
            if s[r] in d:
                l=max(l,d[s[r]]+1)
                
            res=max(res,r-l+1)
            d[s[r]]=r
        return res