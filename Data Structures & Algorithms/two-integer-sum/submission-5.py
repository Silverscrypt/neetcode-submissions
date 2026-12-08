class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        """
        First attempt:
        Find complement in hash by getting frequency
        """

        seen = {}
        
        for i in range(len(nums)):
            complement = target - nums[i]

            if complement in seen:
                    return [seen[complement], i]
            else: 
                seen[nums[i]] = i

        return []