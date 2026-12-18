class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        stack = []
        mp = {}

        for i in range(len(nums2)-1, -1, -1):

            while stack and stack[-1] <= nums2[i]:
                stack.pop()

            if stack:
                mp[nums2[i]] = stack[-1]
            else:
                mp[nums2[i]] = -1

            stack.append(nums2[i])

        result = []

        for num in nums1:
            result.append(mp[num])

        return result