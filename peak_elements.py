def fnd_pk_elmnt(nums):
    left = 0
    right = len(nums) - 1

    while left<right:
        mid = (left + right)//2

        if nums[mid] < nums[mid+1]:
            left = mid+1
        else:
            right = mid
    
    return left

nums = [1, 2, 3, 1]
print(fnd_pk_elmnt(nums))
nums = [1, 2, 1, 3, 5, 6, 4]
print(fnd_pk_elmnt(nums))