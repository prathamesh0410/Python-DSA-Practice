"""
LeetCode 1. Two Sum
Difficulty: Easy
URL: https://leetcode.com/problems/two-sum/
"""

from typing import List


class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        """
        Find two numbers that add up to target.

        Time Complexity: O(n)
        Space Complexity: O(n)
        """
        num_map = {}  # value -> index

        for i, num in enumerate(nums):
            complement = target - num
            if complement in num_map:
                return [num_map[complement], i]
            num_map[num] = i

        return []


# Test cases
if __name__ == "__main__":
    sol = Solution()

    # Example 1
    nums = [2, 7, 11, 15]
    target = 9
    print(f"Input: nums = {nums}, target = {target}")
    print(f"Output: {sol.twoSum(nums, target)}")  # [0, 1]

    # Example 2
    nums = [3, 2, 4]
    target = 6
    print(f"Input: nums = {nums}, target = {target}")
    print(f"Output: {sol.twoSum(nums, target)}")  # [1, 2]

    # Example 3
    nums = [3, 3]
    target = 6
    print(f"Input: nums = {nums}, target = {target}")
    print(f"Output: {sol.twoSum(nums, target)}")  # [0, 1]# trigger workflow
# two-sum solution

Tested and working. Next: add more solutions.
