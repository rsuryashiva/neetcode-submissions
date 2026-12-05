class Solution:

    def encode(self, strs: List[str]) -> str:
        l=[]
        for s in strs:
            l.append(f"{len(s)}#{s}")

        return "".join(l) 

    def decode(self, s: str) -> List[str]:

        l= []
        n=len(s)
        i=0
        print(s)
        while(i<len(s)):
            j=i
            while(i<len(s) and s[i]!='#'):
                i+=1
            k=int(s[j:i])

            l.append(s[i+1:i+1+k])
            i+=k+1
            
        return l 