"""
Problem: 1844. Replace All Digits with Characters (Easy)
Link: https://leetcode.com/problems/replace-all-digits-with-characters/description/?envType=daily-question&envId=2026-12-13
Time Complexity: O(n)
Space Complexity: O(n)

Approach:
For every even positions, the characters are simply added to the output string
else, return the chr value of the incremented ord of the string character.
"""


class Solution:
    def replaceDigits(self, s: str) -> str:
        rS = ""
        for i in range(len(s)):
            if i % 2 == 0:
                rS += s[i]
            else:
                rS += self.shift(s[i - 1], s[i])
        return rS

    def shift(self, s: str, num: int) -> str:
        if num == 0:
            return s
        return chr(ord(s) + int(num))

if __name__ == '__main__':
    s = "a1b2c3d4e"
    sol = Solution().replaceDigits(s)
    print(sol)