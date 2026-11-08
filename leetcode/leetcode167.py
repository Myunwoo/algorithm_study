class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        l, r = 0, len(numbers)-1
        while True:
            curV = numbers[l] + numbers[r]
            if curV == target:
                return [l+1, r+1]
            elif curV > target:
                r -= 1
            elif curV < target:
                l += 1