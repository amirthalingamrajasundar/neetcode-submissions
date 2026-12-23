class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix_arr = []
        suffix_arr = []
        
        prod_so_far = 1
        for num in nums:
            prod_so_far = prod_so_far * num
            prefix_arr.append(prod_so_far)
        
        prod_so_far = 1
        for num in nums[::-1]:
            prod_so_far = prod_so_far * num
            suffix_arr.append(prod_so_far)
        suffix_arr.reverse()
        
        res = []
        for i in range(len(nums)):
            li = i - 1
            ri = i + 1
            if li >= 0 and li < len(nums):
                lp = prefix_arr[li]
            else:
                lp = 1
            if ri >= 0 and ri < len(nums):
                rp = suffix_arr[ri]
            else:
                rp = 1  
            res.append(lp * rp)
        return res