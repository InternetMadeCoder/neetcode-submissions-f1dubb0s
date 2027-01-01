class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        count = {}

        for num in nums:
            count[num] = 1 + count.get(num, 0)

        ans = []
        for num, c in count.items():
            if c > len(nums) // 3:
                ans.append(num)

        return ans