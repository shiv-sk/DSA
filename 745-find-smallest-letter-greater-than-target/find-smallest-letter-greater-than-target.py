class Solution:
    def nextGreatestLetter(self, letters: list[str], target: str) -> str:
        low = 0
        high = len(letters) - 1
        small_char = ""
        while low <= high:
            mid = low + (high - low) // 2
            if letters[mid] > target:
                small_char = letters[mid]
                high = mid - 1
            elif letters[mid] <= target:
                low = mid + 1
            else:
                high = mid - 1
        if not small_char:
            return letters[0]
        return small_char