class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        """
        create a dict
        find instances where the value of a key is > 1
        """
        seen = {}
        for i in nums:
            seen[i] = seen.get(i, 0) + 1
            if seen[i] > 1:
                return True
        return False