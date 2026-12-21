"""
Problem: 217. Contains Duplicate (Easy)
Link: https://leetcode.com/problems/contains-duplicate/
Time Complexity: O(n)
Space Complexity: O(n)

Approach:
For every number in list if the num exists in the counter dict then return True else False.
"""

class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        count = {}
        for num in nums:
            if num in count:
                return True
            count[num] = 1
        return False

if __name__ == '__main__':
    nums = [1, 1, 1, 3, 3, 4, 3, 2, 4, 2]
    sol = Solution()
    containsDuplicateSol = sol.containsDuplicate(nums)
    print(containsDuplicateSol)
