class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = set()

        for i, v in enumerate(nums):
            l, r = i + 1, len(nums) - 1
            while l < r:
                curSum = sum([v, nums[l], nums[r]])

                if curSum == 0:
                    res.add(tuple([v, nums[l], nums[r]]))
                    l += 1
                    r -= 1
                elif curSum > 0:
                    r -= 1 
                elif curSum < 0:
                    l += 1
        
        return list(res)


        