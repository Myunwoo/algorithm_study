class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        l = [1 for _ in range(len(nums))]
        r = [1 for _ in range(len(nums))]
        answer = [1 for _ in range(len(nums))]
        for i in range(len(nums)-1):
            l[i+1] = l[i] * nums[i]
        for i in range(len(nums)-1, 0, -1):
            r[i-1] = r[i] * nums[i]
        
        for i in range(len(nums)):
            answer[i] = l[i] * r[i]
        return answer


class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n = len(nums)
        answer = [1] * n

        # 1. 왼쪽 원소들의 곱
        left = 1
        for i in range(n):
            answer[i] = left
            left *= nums[i]

        # 2. 오른쪽 원소들의 곱
        right = 1
        for i in range(n - 1, -1, -1):
            answer[i] *= right
            right *= nums[i]

        return answer