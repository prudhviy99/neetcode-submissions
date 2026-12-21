class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # use a frequency map num : count
        # use minHeap to keep k elements in it
        # push frequency, num in minheap to maintain k elements
        # after push all keys in fmap, pop k elements from the minheap

        count = {}

        for num in nums:
            count[num] = count.get(num, 0) + 1

        heap = []

        for n in count.keys():
            heapq.heappush(heap, (count[n], n))
            if len(heap) > k:
                heapq.heappop(heap)
        
        res = []

        for i in range(k):
            res.append(heapq.heappop(heap)[1])
        
        return res