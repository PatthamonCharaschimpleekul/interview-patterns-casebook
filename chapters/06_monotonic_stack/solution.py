def brute_force(prices):
    waits = []
    for i in range(len(prices)):
        wait = 0
        for j in range(i + 1, len(prices)):
            if prices[j] > prices[i]:
                wait = j - i
                break
        waits.append(wait)
    return waits


def days_until_higher(prices):
    waits = [0] * len(prices)
    waiting = []
    for today, price in enumerate(prices):
        while waiting and prices[waiting[-1]] < price:
            day = waiting.pop()
            waits[day] = today - day
        waiting.append(today)
    return waits


def brackets_match(text):
    closes = {")": "(", "]": "[", "}": "{"}
    stack = []
    for char in text:
        if char in closes:
            if not stack or stack.pop() != closes[char]:
                return False
        elif char in "([{":
            stack.append(char)
    return not stack


def largest_rectangle(heights):
    best = 0
    stack = []
    for i, height in enumerate(heights + [0]):
        while stack and heights[stack[-1]] >= height:
            top = heights[stack.pop()]
            left = stack[-1] + 1 if stack else 0
            best = max(best, top * (i - left))
        stack.append(i)
    return best
