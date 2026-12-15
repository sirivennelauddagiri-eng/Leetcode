class Solution:
    def subsetsWithDup(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        res = []
        sub = []
        def back(start):
            res.append(sub.copy())
            for i in range(start,len(nums)):
                
                if i > start and nums[i] == nums[i-1]:
                    continue
                sub.append(nums[i])

                back(i+1)
                sub.pop()
        back(0)
        return res