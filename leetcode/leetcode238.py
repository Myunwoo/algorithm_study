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
        answer = [1 for _ in range(len(nums))]

        # 왼쪽 수들의 곱을 기억, 초기값 1
        left = 1
        for i in range(len(nums)):
            # 왼쪽 수들을 기억했으므로 삽입
            answer[i] = left
            # 다음번 순회에 대입하기 위해 현재 수 곱합
            left *= nums[i]
        
        # 오른쪽 수를 기억
        right = 1
        for i in range(len(nums)-1, -1, -1):
            # answer[i]는 answer[0] ... answer[i-1] 까지의 곱임. answer[i+1] 부터 오른쪽 끝까지의 곱인 right를 곱하기
            answer[i] *= right
            right *= nums[i]
        return answer