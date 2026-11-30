class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        """
        First attempt:
        Use 2 dicts and compare the 2 key value pairs

        Second attempt:
        Merge 2 dicts and check if values are even.
        """

        str_s = {}
        str_t = {}
        
        if len(s) != len(t):
            return False

        for occurance_s, occurance_t in zip(s, t):
            str_s[occurance_s] = str_s.get(occurance_s, 0) + 1
            str_t[occurance_t] = str_t.get(occurance_t, 0) + 1

        if str_s == str_t:
            return True

        return False