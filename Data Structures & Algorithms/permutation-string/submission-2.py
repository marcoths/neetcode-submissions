from collections import Counter
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        lens1 = len(s1)
        lens2 = len(s2)
        if lens1 > lens2:
            return False
            
        check_cnt = Counter(s1)
        window = Counter(s2[:lens1]) # {"l":1,"e":1,"c":1}

        if check_cnt == window:
            return True
        
        for i in range(lens1,lens2):
            # i = 3
            # s1[2] = c
            window[s2[i - lens1]] -= 1
            window[s2[i]] += 1
            if window == check_cnt:
                return True
        return False
        