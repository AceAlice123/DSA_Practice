class Solution:
    def fib(self, n: int, memo=None) -> int:
        # Initialize memoization table on the first call
        if memo is None:
            memo = [None] * (n + 1)
        # Base case
        if n <= 1:
            return n
        # Check if the result is already computed
        if memo[n] is not None:
            return memo[n]
        # Recursive step and memoization
        memo[n] = self.fib(n - 1, memo) + self.fib(n - 2, memo)
        
        return memo[n]

## TEST HERE  
s1=Solution()
print(s1.fib(4))
