"""
Problem Description: Remove duplicate values from a sorted array in place.
                    Return the number of unique values, and keep these values
                    at the beginning of the array.
Date Implemented: January 1, 2027
Difficulty Level: Easy
"""

# Define a solution class that groups LeetCode problem methods.
class Solution(object):
    # Remove duplicate values while modifying nums in place.
    def removeDuplicates(self, nums):
        # An empty array has no unique values.
        if not nums:
            # Return 0 because the unique length is zero.
            return 0

        # k tracks the position of the next unique value.
        k = 1
        # i scans the sorted array from the second element.
        for i in range(1, len(nums)):
            # Check whether the current value differs from the last unique value.
            if nums[i] != nums[k - 1]:
                # Place the new unique value at the next unique position.
                nums[k] = nums[i]
                # Move k forward to reserve the following position.
                k += 1

        # Return the number of values that remain unique.
        return k


s = Solution()
print(s.removeDuplicates([1, 1, 2]))