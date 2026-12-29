# Leetcode no : 901 Online Stock Span
# Approach : Monotonic Stack
# Difficulty : Medium
class StockSpanner:

    def __init__(self):
        self.stack = []
        self.index = -1

    def next(self, price: int) -> int:
        self.index += 1
        while self.stack and self.stack[-1][0] <= price:
            self.stack.pop()
        if not self.stack:
            span = self.index + 1
        else:
            span = self.index - self.stack[-1][1]
        self.stack.append((price,self.index))
        return span


# Your StockSpanner object will be instantiated and called as such:
# obj = StockSpanner()
# param_1 = obj.next(price)
