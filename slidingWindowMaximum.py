from collections import deque

def slidingWindowMaximum(nums, k):
    n = len(nums)
    dq = deque()
    
    res = []
    
    if n==0:
        return
    
    for i in range(0, n):
        if dq and dq[0]<=i-k:
            dq.popleft()
        while dq and nums[i]>=nums[dq[-1]]:
            dq.pop()
        dq.append(i)
        if(i >= k-1):
            res.append(nums[dq[0]])
    return res

nums = [1, 3, -1, -3, 5, 3, 6, 7]
k = 3
print(f"Window Maxima: {slidingWindowMaximum(nums, k)}")
