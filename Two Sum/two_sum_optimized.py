# Problem: Two Sum
# Approach: Hash Map (Dictionary)
# Description: Uses a dictionary to store visited numbers
# and their indices, reducing the search time.
# Time Complexity: O(n)
# Space Complexity: O(n)

class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        
        seen = {}

        for i in range(len(nums)):
            num = nums[i]
            need = target - num

            if need in seen:
                return[seen[need],i]
                
            seen[num]=i


# Test the solution
obj = Solution()

nums = [2, 7, 11, 15]
target = 9

result = obj.twoSum(nums, target)

print("Output:", result)