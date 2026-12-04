from collections import Counter,defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d=defaultdict(list)

        for x in strs:
            k=tuple(sorted(Counter(x).items()))
            d[k].append(x)

        return list(d.values())