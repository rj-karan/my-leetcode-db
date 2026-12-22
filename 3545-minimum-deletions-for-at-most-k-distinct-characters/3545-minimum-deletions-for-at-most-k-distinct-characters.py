from collections import Counter

class Solution:
    def minDeletion(self,s:str,k:int)->int:
        f=sorted(Counter(s).values())
        l=len(f)
        if l>k:
            return sum(f[:l-k])
        return 0