class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        count_t, count_s = {}, {}
        for c in s:
            count_t[c] = 1+ (count_t.get(c, 0))
        

        for c in t:
            count_s[c] = 1+ (count_s.get(c, 0))

        if count_t == count_s:
            return True
        else:
            return False 