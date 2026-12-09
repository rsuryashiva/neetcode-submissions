class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        a=[0]*26
        n=len(s)
        l=0
        r=0
        windlen=0
        ans=0
        while l<n and r<n:
            a[ord(s[r])-ord('A')]+=1
            windlen+=1

            if windlen - max(a) > k:
                a[ord(s[l])-ord('A')]-=1
                l+=1
                windlen-=1
            ans=max(ans,windlen)
            r+=1

        return ans
