#
# @lc app=leetcode id=198 lang=python3
#
# [198] House Robber
#

# @lc code=start
class Solution:
    def rob(self, nums: list[int]) -> int:
        prev = prev2 = 0
        for num in nums:
            prev, prev2 = max(prev, prev2 + num), prev
        return prev
# @lc code=end

