class Solution:
    def getMoneyAmount(self, n: int) -> int:
        dp = [[0] * (n + 1) for _ in range(n + 1)]

        # Iterate over interval lengths from 2 up to n.
        for length in range(2, n + 1):
            for left in range(1, n - length + 2):
                right = left + length - 1
                best = float("inf")

                for x in range(left, right):
                    worst_case = x + max(dp[left][x - 1], dp[x + 1][right])
                    if worst_case < best:
                        best = worst_case

                dp[left][right] = best

        return dp[1][n]
        