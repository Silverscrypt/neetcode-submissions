class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        
        res = []
        nums.sort()

        for i, a in enumerate(nums):
            if a > 0: # you cannot get a 3sum of 0 with just positive nums
                break

            if i > 0 and a == nums[i - 1]: # skip duplicates
                continue

            lp, rp = i + 1, len(nums) - 1

            while lp < rp:
                tsum = a + nums[lp] + nums[rp]
                if tsum > 0:
                    rp -= 1
                elif tsum < 0:
                    lp += 1
                else:
                    res.append([a, nums[lp], nums[rp]])
                    lp += 1
                    rp -= 1
                    while nums[lp - 1] == nums[lp] and lp < rp: # skip duplicates
                        lp += 1
        
        return res