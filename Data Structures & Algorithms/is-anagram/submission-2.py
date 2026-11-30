class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        """
        First attempt:
        Use 2 dicts and compare the 2 key value pairs

        Second attempt:
        Concise

        Third attempt:
        Hash Table w/ Array; use unicode values to mathematically
        find anagrams by adding s and subtracting t
        """

        # differing lengths are not anagrams
        if len(s) != len(t):
            return False

        # array of 26 letters
        x = [0] * 26

        # count letters in s and t; complement of unicode determines index
        # increment s, decrement t
        # 0 'occurances' in each letter if anagram
        for i in range(len(s)):
            x[ord(s[i]) - ord('a')] += 1
            x[ord(t[i]) - ord('a')] -= 1

        # check if any occurance != 0
        for val in x:
            if val != 0:
                return False
        return True