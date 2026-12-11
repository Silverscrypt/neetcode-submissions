class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        

        lp, rp = 0, len(numbers) - 1

        while lp < rp:
            tsum = numbers[lp] + numbers[rp]

            if tsum > target:
                rp -=1
                continue
            elif tsum < target:
                lp += 1
                continue
            else:
                return [lp + 1, rp + 1]
            

