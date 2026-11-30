class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        """
        First attempt:
        Use 2 dicts and compare the 2 key value pairs (my best)

        Second attempt:
        Concise

        Third attempt:
        Hash Table w/ Array; use unicode values to mathematically
        find anagrams by adding s and subtracting t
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