from collections import Counter

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        count = Counter(s1)

        for i in range(len(s1)):
            count[s2[i]] -= 1

        
        lp = 0
        rp = len(s1) - 1

        while True:
            if all(v == 0 for v in count.values()):
                return True
            rp += 1
            if rp == len(s2):
                return False
            count[s2[lp]] += 1
            lp += 1
            count[s2[rp]] -= 1





        

        