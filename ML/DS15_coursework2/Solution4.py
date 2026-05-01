
def find_min_difference(arr, m):
    if m == 0 or m > len(arr):
        return 0
    arr.sort()
    min_diff = float('inf')
    for i in range(len(arr) - m + 1):
        diff = arr[i + m - 1] - arr[i]
        min_diff = min(min_diff, diff)
    return min_diff

if __name__ == "__main__":
    arr1 = [7, 3, 2, 4, 9, 12, 56]
    print("Minimum Difference is", find_min_difference(arr1, 3))  

    arr2 = [3, 4, 1, 9, 56, 7, 9, 12]
    print("Minimum Difference is", find_min_difference(arr2, 5)) 
