class Solution:
    def findLHS(self, nums: List[int]) -> int:
        mp = {}
        result = 0
        
        for num in nums:
            mp[num] = mp.get(num, 0) + 1
        
        for num in nums:
            if num + 1 in mp:
                result = max(result, mp[num] + mp[num + 1])
        
        return result
