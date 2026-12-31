class Solution:
    def findPeakElement(self, nums: list[int]) -> int:
        # peak_element = 0
        # for i in range(len(nums) - 1):
        #     if nums[i] > nums[i + 1]:
        #         return i
        # return len(nums) - 1

        low = 0
        high = len(nums) - 1
        while low < high:
            mid = low + (high - low) // 2
            if nums[mid] < nums[mid + 1]:
                low = mid + 1
            else:
                high = mid
        return low