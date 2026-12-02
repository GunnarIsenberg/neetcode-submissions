class Solution:
    from math import prod
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        prefix = [1] * len(nums)
        suffix = [1] * len(nums)
            
        running_tot = 1
        for i in range(n):
            prefix[i] = running_tot
            running_tot *= nums[i]

        running_tot = 1
        for i in range(n - 1, -1, -1):
            suffix[i] = running_tot
            running_tot *= nums[i]

        res = []
        for i in range(n):
            res.append(prefix[i] * suffix[i])
        return res
