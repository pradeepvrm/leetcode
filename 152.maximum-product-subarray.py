#
# @lc app=leetcode id=152 lang=python3
#
# [152] Maximum Product Subarray
#
# https://leetcode.com/problems/maximum-product-subarray/description/
#
# algorithms
# Medium (37.34%)
# Likes:    20992
# Dislikes: 853
# Total Accepted:    2.3M
# Total Submissions: 6.1M
# Testcase Example:  '[2,3,-2,4]'
#
# Given an integer array nums, find a subarray that has the largest product,
# and return the product.
# 
# The test cases are generated so that the answer will fit in a 32-bit
# integer.
# 
# Note that the product of an array with a single element is the value of that
# element.
# 
# 
# ​​​​​​​Example 1:
# 
# 
# Input: nums = [2,3,-2,4]
# Output: 6
# Explanation: [2,3] has the largest product 6.
# 
# 
# Example 2:
# 
# 
# Input: nums = [-2,0,-1]
# Output: 0
# Explanation: The result cannot be 2, because [-2,-1] is not a subarray.
# 
# 
# 
# Constraints:
# 
# 
# 1 <= nums.length <= 2 * 10^4
# -10 <= nums[i] <= 10
# The product of any subarray of nums is guaranteed to fit in a 32-bit
# integer.
# 
# 
#

# @lc code=start
class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        curMax = curMin = 1
        res = nums[0]

        for i in nums[1:]:
            tempMax = curMax * i
            tempMin = curMin * i
            
            curMax = max(tempMax, tempMin, i)
            curMin = min(tempMax, tempMin, i)
        res = max(res, curMax)

        return res
        
# @lc code=end

