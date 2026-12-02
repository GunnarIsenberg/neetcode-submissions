class Solution:
    from math import prod
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        num_zeros = sum(1 for num in nums if num == 0)
        res = [0] * len(nums)

        if num_zeros > 1:
            return res
                
        product = math.prod(num for num in nums if num != 0)
        
        for index, val in enumerate(nums):
            if num_zeros == 1:
                if val == 0:
                    res[index] = product
                else:
                    res[index] = 0
            else:
                res[index] = int(product / val)
        
        return res
            