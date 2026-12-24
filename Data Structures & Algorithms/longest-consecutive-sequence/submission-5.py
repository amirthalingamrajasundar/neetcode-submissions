class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        h = set(nums)
        start_seen_so_far = set()
        max_length_so_far = 0
        for num in nums:
            if not num - 1 in h and num not in start_seen_so_far:
                length = 0
                start = num
                while start in h:
                    start += 1
                    length += 1
                if max_length_so_far < length:
                    max_length_so_far = length
                start_seen_so_far.add(num)
        return max_length_so_far
