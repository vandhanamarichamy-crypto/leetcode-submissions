class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        sets = {}
        for i in range(len(nums)):
            if nums[i] in sets:
                return True
            else:
                sets[nums[i]] = i
        return False