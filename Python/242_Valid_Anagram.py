"""
Problem: 242. Valid Anagram (Easy)
Link: https://leetcode.com/problems/valid-anagram/description/
Time Complexity: O(n)
Space Complexity: O(n)

Approach:
Two Dict Counters of characters in the string and compare them!
"""
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        cA, cB = {}, {}
        for i in s:
            cA[i] = cA.get(i, 0) + 1
        for j in t:
            cB[j] = cB.get(j, 0) + 1
        if cA == cB:
            return True
        return False
    
if __name__ == "__main__":
    s, t = "racecar", "carrace"
    sol = Solution()
    validAnagramSol = sol.isAnagram(s, t)
    print(validAnagramSol)