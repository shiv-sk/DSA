class Solution:
    def findLucky(self, arr: list[int]) -> int:
        count = {}
        for num in arr:
            count[num] = count.get(num, 0) + 1
        lucky_number = -1
        for key in count:
            if key == count[key]:
                lucky_number = max(key, lucky_number)
        return lucky_number