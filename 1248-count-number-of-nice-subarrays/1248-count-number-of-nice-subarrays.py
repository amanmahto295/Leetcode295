class Solution:
    def numberOfSubarrays(self, nums: list[int], k: int) -> int:
        left = 0
        odd = 0
        count = 0
        result = 0

        for right in range(len(nums)):
            if nums[right] % 2 != 0:
                odd += 1
                count = 0

            while odd == k:
                count += 1

                if nums[left] % 2 != 0:
                    odd -= 1

                left += 1

            result += count

        return result