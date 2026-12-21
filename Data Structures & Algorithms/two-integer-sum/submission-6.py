from collections import defaultdict
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        h = defaultdict(int)
        for i, num in enumerate(nums):
            diff = target - num
            if h[diff] > 0:
                return [h[diff]-1, i]
            h[num] = i + 1
        return []