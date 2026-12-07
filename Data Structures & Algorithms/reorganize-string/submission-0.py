class Solution:
    def reorganizeString(self, s: str) -> str:
        heap = [(-count, ch) for ch, count in Counter(s).items()]
        heapq.heapify(heap)
        result = []
        held = None                            # the letter just used, kept out for one turn
        while heap:
            count, ch = heapq.heappop(heap)    # most frequent letter that is allowed now
            result.append(ch)
            if held:
                heapq.heappush(heap, held)
            held = (count + 1, ch) if count + 1 < 0 else None
        return "".join(result) if len(result) == len(s) else ""