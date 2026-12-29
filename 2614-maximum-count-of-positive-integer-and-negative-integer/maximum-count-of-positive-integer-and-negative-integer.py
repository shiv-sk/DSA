class Solution:
    def maximumCount(self, nums: list[int]) -> int:
        # 1. Find index of first number >= 0 (count of negatives)
        low, high = 0, len(nums) - 1
        neg_count = len(nums)
        while low <= high:
            mid = low + (high - low) // 2
            if nums[mid] >= 0:
                neg_count = mid
                high = mid - 1
            else:
                low = mid + 1

        # 2. Find index of first number > 0 (start of positives)
        low, high = 0, len(nums) - 1
        first_pos = len(nums)
        while low <= high:
            mid = low + (high - low) // 2
            if nums[mid] > 0:
                first_pos = mid
                high = mid - 1
            else:
                low = mid + 1

        pos_count = len(nums) - first_pos
        return max(neg_count, pos_count)
