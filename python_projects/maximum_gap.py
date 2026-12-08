class Solution:
    def maximumGap(self, nums: list[int]) -> int:

        n = len(nums)

        if n < 2:
            return 0

        mini = min(nums)
        maxi = max(nums)

        if mini == maxi:
            return 0

        bucketSize = max(1, (maxi - mini + n - 2) // (n - 1))

        bucketCount = (maxi - mini) // bucketSize + 1

        buckets = [[float('inf'), float('-inf')] for _ in range(bucketCount)]

        for num in nums:
            index = (num - mini) // bucketSize

            buckets[index][0] = min(buckets[index][0], num)
            buckets[index][1] = max(buckets[index][1], num)

        maxGap = 0
        prevMax = mini

        for bucketMin, bucketMax in buckets:

            if bucketMin == float('inf'):
                continue

            maxGap = max(maxGap, bucketMin - prevMax)

            prevMax = bucketMax

        return maxGap
