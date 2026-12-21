"""
Problem: 1. Two Sum (Easy)
Link: https://leetcode.com/problems/two-sum/
Time Complexity: O(n)
Space Complexity: O(n)

Approach:
For every number in list find the difference from the target and check if the dict contains the diff as a key if not then store the number with its index else return the indices from the dict.
"""
class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        count = {}
        for i in range(len(nums)):
            num = nums[i]
            diff = target - num
            if diff in count.keys():
                return [count[diff], i]
            count[num] = i
            print(count)
        return [0, 0]
    
if __name__ == '__main__':
    nums = [2, 5, 7, 9, 11]
    target = 16
    sol = Solution()
    twoSumSol = sol.twoSum(nums, target)
    print(twoSumSol)
    