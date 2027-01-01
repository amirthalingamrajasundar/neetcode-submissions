class Solution:
    def maxArea(self, heights: List[int]) -> int:
        i = 0
        j = len(heights) - 1
        max_so_far = 0
        while i < j:
            w = j - i
            l = min(heights[i], heights[j])
            c = w * l
            if max_so_far < c:
                max_so_far = c
            if heights[i] < heights[j]:
                i += 1
            else:
                j -= 1
        return max_so_far