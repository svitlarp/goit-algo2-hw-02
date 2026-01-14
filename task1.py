def min_max(arr):

    """
    Function that returns tuple of two values: min amd max elements of the array
    """

    if len(arr) == 1:
        return (arr[0], arr[0])
    if len(arr) == 2:
        return min(arr[0], arr[1]), max(arr[0], arr[1])
    

    mid = len(arr)//2 

    left_min, left_max = min_max(arr[:mid]) 
    right_min, right_max = min_max(arr[mid:])  

    return min(left_min, right_min), max(left_max, right_max)


arr = [3, 25, 7, 9, 11, 19, 12, 87, 1]
print(min_max(arr))
