class Solution(object):
    def smallerNumbersThanCurrent(self, nums):
        max_num = max(nums)

        # Frequency array
        count = [0] * (max_num + 1)

        # Count frequency of each number
        for num in nums:
            count[num] += 1

        # Convert frequency to cumulative count
        for i in range(1, len(count)):
            count[i] += count[i - 1]

        # Build answer
        result = []

        for num in nums:
            if num == 0:
                result.append(0)
            else:
                result.append(count[num - 1])

        return result