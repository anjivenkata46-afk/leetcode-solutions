class Solution:
    def lexicalOrder(self, n: int) -> list[int]:
        result: list[int] = []
        curr = 1

        for _ in range(n):
            result.append(curr)

            if curr * 10 <= n:
                curr *= 10
            else:
                if curr >= n:
                    curr //= 10
                while curr % 10 == 9:
                    curr //= 10
                curr += 1

        return result