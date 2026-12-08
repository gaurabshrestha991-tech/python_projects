class Solution:
    def findMissingRanges(self, nums: list[int], lower: int, upper: int) -> list[str]:

        result = []
        prev = lower - 1

        for num in nums:
            if num - prev >= 2:
                start = prev + 1
                end = num - 1


                if start == end:
                    result.append(str(start))
                else:
                    result.append(f"{start}->{end}")

            prev = num

        if upper - prev >= 1:
            start = prev + 1
            end = upper
            
            if start == end:
                result.append(str(start))

            else:
                result.append(f"{start}->{end}")

        return result
