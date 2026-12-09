class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        """
        First attempt:
        Use 2 dicts and compare the 2 key value pairs

        Second attempt:
        Merge 2 dicts and check if values are even.
        """

        count = [0] * 26
        
        if len(s) != len(t):
            return False

        for i in range(len(s)):
            count[ord(s[i]) - ord('a')] += 1
            count[ord(t[i]) - ord('a')] -= 1

        for val in count:
            if val != 0:
                return False
        return True