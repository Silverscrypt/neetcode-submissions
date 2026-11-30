class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        """
        First attempt:
        create a dict
        find instances where the value of a key is > 1

        Second attempt (more elegant):
        create an empty set
        add elements that are seen (uniqueness)
        check if element is in seen (determines duplicates)
        """

        seen = set()
        for i in nums:
            if i in seen:
                return True
            seen.add(i)
        return False