class Solution:
    def countNumbersWithUniqueDigits(self, n: int) -> int:
        if n == 0:
            return 1

        total = 1
        current = 9
        available = 9

        for _ in range(n):
            total += current
            current *= available
            available -= 1

        return total