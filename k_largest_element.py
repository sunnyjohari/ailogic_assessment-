def fnd_k_largest(nums, k):
    heap = []

    def push(val):
        heap.append(val)

        idx = len(heap) - 1

        while idx>0:
            parent = (idx-1)//2

            if heap[parent]<=heap[idx]:
                break

            heap[parent], heap[idx] = heap[idx], heap[parent]
            idx = parent

    def pop():
        if len(heap) == 1:
            return heap.pop()
        
        root = heap[0]
        heap[0] = heap.pop()

        idx = 0
        n = len(heap)

        while True:
            left = 2*idx+1
            right = 2*idx+2
            smallest = idx

            if left<n and heap[left]<heap[smallest]:
                smallest = left
            if right<n and heap[right]<heap[smallest]:
                smallest = right

            if smallest == idx:
                break

            heap[idx],heap[smallest]=heap[smallest],heap[idx]

            idx = smallest

        return root
    
    for num in nums:
        push(num)

        if len(heap)>k:
            pop()

    return heap[0]

nums = [3, 2, 1, 5, 6, 4]
k = 2

print(fnd_k_largest(nums,k))

nums = [3, 2, 3, 1, 2, 4, 5, 5, 6]
k = 4

print(fnd_k_largest(nums,k))