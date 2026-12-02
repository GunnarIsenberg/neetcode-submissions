class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen = set()

        for num in nums:
            seen.add(num)

        res = 0

        for i, v in enumerate(nums):
            if v - 1 not in seen:
                tmp = 1
                need = v + 1
                if need in seen:
                    while need in seen:
                        tmp += 1
                        need += 1
                res = max(tmp, res)
        
        return res

