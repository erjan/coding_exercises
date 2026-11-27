
#algo monster , both approaches shown!

import heapq
from collections import Counter
def top_k_frequent_elements(nums: list[int], k: int) -> list[int]:

    fr = dict(Counter(nums))


    # option a - use (count,num)
    fr = [(freq, num) for num, freq in fr.items()]
    heapq.heapify(fr)

    to_remove = len(fr)- k

    for _ in range(to_remove):
        elem_freq, elem = heapq.heappop(fr)

    res1 = [ (num, frq) for frq, num in fr]        

    #option b - use (-count, num) aka maxheap

    fr = dict(Counter(nums))
    fr = [(-frq, num) for num, frq in fr.items()]
    heapq.heapify(fr)
    res2 = []
    for _ in range(k):
        neg_freq, elem = heapq.heappop(fr)
        res2.append((elem, -neg_freq))

    key_fn = lambda pair: (-pair[1],pair[0])
    res1.sort(key = key_fn)
    res2.sort(key = key_fn)
    print(res1)
    print(res2)



if __name__ == "__main__":
    nums = [1,1,1,2,2,3, 17,-1, 60,60,60,60,60,60, 23,23,23,23 ]
    k = 3

    res = top_k_frequent_elements(nums, k)

    

