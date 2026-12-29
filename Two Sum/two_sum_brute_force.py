# Problem: Two Sum
# Approach: Brute Force
# Description: Checks all possible pairs to find two numbers
# whose sum equals the target and returns their indices.
# Time Complexity: O(n^2)
# Space Complexity: O(1)

class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        
        for i in range(len(nums)) :
            for j in range(i + 1 , len(nums)) :
                if nums[i] + nums[j] == target :
                    return[i , j]


# Test the solution
obj = Solution()

nums = [2, 7, 11, 15]
target = 9

result = obj.twoSum(nums, target)

print("Output:", result)