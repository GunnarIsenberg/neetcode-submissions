class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = [set() for i in range(len(nums) + 1)]
        countMap = {}

        for num in nums:
            #Not in the map yet
            if num not in countMap.keys():
                counts[0].add(num)
                countMap[num] = 0
            
            #is in the map:
            curLocation = countMap[num]

            counts[curLocation].remove(num)
            counts[curLocation + 1].add(num)

            countMap[num] += 1
       
        res = []
        for i in range(len(nums), -1, -1):
            if k == 0:
                return res
            for num in counts[i]:
                res.append(num)
                k -= 1
        
        return res

            
            

        
