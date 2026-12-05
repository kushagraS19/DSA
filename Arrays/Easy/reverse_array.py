arr = [1,2,3,4,5,6,11]
r = len(arr) - 1
l = 0

while l < r:
    arr[l] , arr[r] = arr[r] , arr[l]
    l += 1
    r -= 1

print(arr)