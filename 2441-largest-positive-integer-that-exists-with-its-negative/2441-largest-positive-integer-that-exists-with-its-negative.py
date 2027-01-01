class Solution:
    def findMaxK(self, nums: list[int]) -> int:
        ans = -1
        s = set(nums)
        for num in nums:
            if num>0 and -num in s:
                ans = max(ans,num)
        return ans