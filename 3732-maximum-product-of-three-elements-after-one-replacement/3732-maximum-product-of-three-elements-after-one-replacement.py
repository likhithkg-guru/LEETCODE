class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums.sort()
        q = 100000
        return max(nums[0] * nums[1] * q ,
                    nums[-1] * nums[-2] * q,
                    nums[0] * nums[-1] * -q)