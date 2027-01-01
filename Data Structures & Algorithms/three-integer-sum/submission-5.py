from collections import defaultdict
class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums)
        res = []
        seen = defaultdict(int)
        for i in range(len(nums)):
            j = i + 1
            k = len(nums) - 1
            while j < k:
                total = nums[i] + nums[j] + nums[k]
                if total > 0:
                    k -= 1
                elif total < 0:
                    j += 1
                else:
                    triplet = [nums[i], nums[j], nums[k]]
                    key = "#".join([str(num) for num in triplet])
                    if not seen[key]:
                        res.append(triplet)
                        seen[key] = 1
                    j += 1
        return res