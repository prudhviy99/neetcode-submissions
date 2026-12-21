class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # bucket sort
        # idea is to have buckets of freq when freq[i] is a list of all the numbers with that frequency
        # first we need a freq map for num : count
        # then for every num in fmap, we append the key into freq[count]
        # lastly we can directly return last k elements in freq buckets

        fmap = {}
        freq = [[] for i in range(len(nums) + 1)]

        for num in nums:
            fmap[num] = 1 + fmap.get(num, 0)

        for num, count in fmap.items():
            freq[count].append(num)

        res = []

        for i in range(len(freq) - 1, 0, -1):
            for num in freq[i]:
                res.append(num)
                if len(res) == k:
                    return res