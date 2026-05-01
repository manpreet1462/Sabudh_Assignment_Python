
def count_pairs(arr, k):
    count = 0
    n = len(arr)
    for i in range(n):
        for j in range(i+1, n):
            if arr[i] + arr[j] == k:
                count += 1
    return count

if __name__ == "__main__":
    arr1 = [1, 5, 7, -1]
    print("Output:", count_pairs(arr1, 6)) 

    arr2 = [1, 5, 7, -1, 5]
    print("Output:", count_pairs(arr2, 6)) 
