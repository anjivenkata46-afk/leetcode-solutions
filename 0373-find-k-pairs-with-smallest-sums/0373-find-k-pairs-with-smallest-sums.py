import heapq


class Solution:
    def kSmallestPairs(self, nums1: list[int], nums2: list[int], k: int) -> list[list[int]]:
        heap: list[tuple[int, int, int]] = []
        limit = min(k, len(nums1))

        for i in range(limit):
            heapq.heappush(heap, (nums1[i] + nums2[0], i, 0))

        result: list[list[int]] = []
        while heap and len(result) < k:
            _, i, j = heapq.heappop(heap)
            result.append([nums1[i], nums2[j]])
            if j + 1 < len(nums2):
                heapq.heappush(heap, (nums1[i] + nums2[j + 1], i, j + 1))

        return result