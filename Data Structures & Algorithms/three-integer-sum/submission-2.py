class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums)
        n = len(nums)
        tri = []
        for i in range(n):
            left = i+1
            right = n-1
            while left<right:
                total =  nums[i]+nums[left]+nums[right]
                if total == 0:
                    if ([nums[i], nums[left], nums[right]]) not in tri:
                        tri.append([nums[i], nums[left], nums[right]])
                    left+=1
                    right-=1
                elif total<0:
                    left+=1
                else:
                    right-=1
                
        return tri