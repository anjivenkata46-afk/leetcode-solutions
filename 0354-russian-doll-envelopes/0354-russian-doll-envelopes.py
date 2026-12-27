import bisect


class Solution:
    def maxEnvelopes(self, envelopes: list[list[int]]) -> int:
        # Sort width ascending, height descending for ties.
        envelopes.sort(key=lambda env: (env[0], -env[1]))

        tails: list[int] = []
        for _, h in envelopes:
            idx = bisect.bisect_left(tails, h)
            if idx == len(tails):
                tails.append(h)
            else:
                tails[idx] = h

        return len(tails)