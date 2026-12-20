def solution(prices):
    answer = [0 for _ in range(len(prices))]
    
    for i in range(len(prices)):
        count = 0
        for j in range(i+1, len(prices)):
            count += 1 
            if prices[j] < prices[i]:
                break
        answer[i] = count
    return answer




def solution(prices):
    n = len(prices)
    answer = [n - i - 1 for i in range(n)]
    print(answer)
    stack = []

    for i in range(n):
        while stack and prices[stack[-1]] > prices[i]:
            j = stack.pop()
            answer[j] = i - j

        stack.append(i)

    return answer