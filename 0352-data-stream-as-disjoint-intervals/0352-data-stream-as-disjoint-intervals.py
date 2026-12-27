import bisect


class SummaryRanges:
    def __init__(self):
        self.intervals: list[list[int]] = []

    def addNum(self, value: int) -> None:
        intervals = self.intervals
        n = len(intervals)

        # Find the first interval whose start is strictly greater than value.
        idx = bisect.bisect_right(intervals, [value, float("inf")])

        # Check if already covered by the previous interval.
        if idx > 0 and intervals[idx - 1][1] >= value:
            return

        merge_prev = idx > 0 and intervals[idx - 1][1] + 1 == value
        merge_next = idx < n and intervals[idx][0] - 1 == value

        if merge_prev and merge_next:
            intervals[idx - 1][1] = intervals[idx][1]
            del intervals[idx]
        elif merge_prev:
            intervals[idx - 1][1] = value
        elif merge_next:
            intervals[idx][0] = value
        else:
            intervals.insert(idx, [value, value])

    def getIntervals(self) -> list[list[int]]:
        return [interval[:] for interval in self.intervals]
        