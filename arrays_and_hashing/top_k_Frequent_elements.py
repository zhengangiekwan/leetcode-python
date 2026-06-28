import heapq
from collections import Counter


class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        count = Counter(nums)  # {num: freq}

        # 堆
        heap = []
        for num, freq in count.items():
            heapq.heappush(heap, (freq, num))
            if len(heap) > k:
                heapq.heappop(heap)
        return [num for _, num in heap]

    def topKFrequent1(self, nums: list[int], k: int) -> list[int]:
        count = Counter(nums)  # {num: freq}

        buckets = [[] for _ in range(len(nums) + 1)]
        for num, freq in count.items():
            buckets[freq].append(num)

        res = []
        for freq in range(len(nums), 0, -1):
            for num in buckets[freq]:
                res.append(num)
                if len(res) == k:
                    return res

        return res


if __name__ == "__main__":
    sol = Solution()

    nums = [1, 2, 1, 2, 1, 2, 3, 1, 3, 2]
    k = 2
    res = sol.topKFrequent1(nums, k)
    print(res)
