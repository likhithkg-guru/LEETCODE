class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        pos = {}
        for i in range(len(nums)):
            pos[nums[i]] = i
        for op in operations:
            old = op[0]
            new = op[1]
            index = pos[old]
            nums[index] = new
            pos[new] = index
            del pos[old]
        return nums