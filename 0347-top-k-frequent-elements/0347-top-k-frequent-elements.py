class Solution(object):
    def topKFrequent(self, nums, k):
        frequency = {}

        for num in nums:
            frequency[num] = 1 + frequency.get(num,0)

        return heapq.nlargest(k, frequency, key=frequency.get)