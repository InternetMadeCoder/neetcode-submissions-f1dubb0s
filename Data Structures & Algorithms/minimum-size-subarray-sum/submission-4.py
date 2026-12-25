class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        summ = 0
        minLen = float('inf')

        left = 0
        for right in range(len(nums)):
            summ = summ + nums[right]

            while summ >= target:
                minLen = min(minLen, right-left+1)
                summ = summ - nums[left]
                left = left + 1

        return minLen if minLen < float('inf') else 0