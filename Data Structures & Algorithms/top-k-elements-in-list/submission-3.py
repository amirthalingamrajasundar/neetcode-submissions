from collections import defaultdict
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        h = defaultdict(int)
        for num in nums:
            h[num] += 1
        l = [[] for i in range(len(nums) + 1)]
        print("len of nums: " + str(len(nums)))
        print("len of l: " + str(len(l)))
        max_so_far = 0
        for key in h.keys():
            l[h[key]].append(key)
            if max_so_far < h[key]:
                max_so_far = h[key]
        res = []
        index = max_so_far
        while len(res) < k and index >= 0:
            arr = l[index]
            for num in arr:
                res.append(num)
                if len(res) >= k:
                    break
            index  -= 1
        return res
