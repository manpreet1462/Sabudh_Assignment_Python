
def rearrange(arr):
    for i in range(len(arr)):
        if arr[i] < 0:
            j = i
            while j > 0 and arr[j-1] >= 0:
                arr[j], arr[j-1] = arr[j-1], arr[j]
                j -= 1
    return arr

if __name__ == "__main__":
    arr1 = [-12, 11, -13, -5, 6, -7, 5, -3, -6]
    print("Input:", arr1)
    print("Output:", rearrange(arr1[:]))

    arr2 = [-12, 11, 13, -5, 6, -7, 5, -3, 8]
    print("\nInput:", arr2)
    print("Output:", rearrange(arr2[:]))
