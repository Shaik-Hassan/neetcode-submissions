class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        m = {}

        for n in nums:
            m[n] = m.get(n, 0) + 1
        
        order = []
        for n in m:
            heapq.heappush(order, (m[n], n))
        
        while len(order) > k:
            heapq.heappop(order)
        
        res = []
        for k in order:
            res.append(k[1])
        
        return res
