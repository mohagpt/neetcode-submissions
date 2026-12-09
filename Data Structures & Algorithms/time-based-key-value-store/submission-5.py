from bisect import bisect_right

class TimeMap:

    def __init__(self):
        self.times = defaultdict(list)     # key -> timestamps, increasing
        self.values = defaultdict(list)    # key -> values, same positions

    def set(self, key, value, timestamp):
        self.times[key].append(timestamp)
        self.values[key].append(value)

    def get(self, key, timestamp):
        times = self.times.get(key, [])
        i = bisect_right(times, timestamp) # number of entries with time <= timestamp
        return self.values[key][i - 1] if i else ""

        
