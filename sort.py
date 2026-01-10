# =====================================
# PYTHON SORTING ALGORITHMS (REWRITTEN)
# =====================================

# -------- SELECTION SORT --------
def selection_sort(arr):
    n = len(arr)
    for i in range(n):
        min_index = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j
        arr[i], arr[min_index] = arr[min_index], arr[i]


arr1 = [29, 10, 14, 37, 13]
selection_sort(arr1)
print("Selection Sort:", arr1)


# -------- BUBBLE SORT --------
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(n - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]


arr2 = [5, 1, 4, 2, 8]
bubble_sort(arr2)
print("Bubble Sort:   ", arr2)


# -------- INSERTION SORT --------
def insertion_sort(arr):
    for i in range(1, len(arr)):
        current = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > current:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = current


arr3 = [9, 3, 1, 5, 4]
insertion_sort(arr3)
print("Insertion Sort:", arr3)


# -------- MERGE SORT --------
def merge_sort(arr):
    if len(arr) <= 1:
        return

    mid = len(arr) // 2
    left = arr[:mid]
    right = arr[mid:]

    merge_sort(left)
    merge_sort(right)

    i = j = k = 0
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            arr[k] = left[i]
            i += 1
        else:
            arr[k] = right[j]
            j += 1
        k += 1

    while i < len(left):
        arr[k] = left[i]
        i += 1
        k += 1

    while j < len(right):
        arr[k] = right[j]
        j += 1
        k += 1


arr4 = [38, 27, 43, 3, 9, 82, 10]
merge_sort(arr4)
print("Merge Sort:    ", arr4)


# -------- QUICK SORT --------
def quick_sort(arr):
    if len(arr) <= 1:
        return arr

    pivot = arr[-1]
    left = []
    right = []

    for x in arr[:-1]:
        if x <= pivot:
            left.append(x)
        else:
            right.append(x)

    return quick_sort(left) + [pivot] + quick_sort(right)


arr5 = [7, 2, 1, 6, 8, 5, 3, 4]
print("Quick Sort:    ", quick_sort(arr5))


# -------- COUNTING SORT --------
def counting_sort(arr):
    max_value = max(arr)
    count = [0] * (max_value + 1)

    for num in arr:
        count[num] += 1

    index = 0
    for i in range(len(count)):
        while count[i] > 0:
            arr[index] = i
            index += 1
            count[i] -= 1


arr6 = [4, 2, 2, 8, 3, 3, 1]
counting_sort(arr6)
print("Counting Sort: ", arr6)


# -------- RADIX SORT --------
def radix_sort(arr):
    max_value = max(arr)
    exp = 1

    while max_value // exp > 0:
        counting_digit_sort(arr, exp)
        exp *= 10


def counting_digit_sort(arr, exp):
    output = [0] * len(arr)
    count = [0] * 10

    for num in arr:
        digit = (num // exp) % 10
        count[digit] += 1

    for i in range(1, 10):
        count[i] += count[i - 1]

    for i in range(len(arr) - 1, -1, -1):
        digit = (arr[i] // exp) % 10
        output[count[digit] - 1] = arr[i]
        count[digit] -= 1

    for i in range(len(arr)):
        arr[i] = output[i]


arr7 = [170, 45, 75, 90, 802, 24, 2, 66]
radix_sort(arr7)
print("Radix Sort:    ", arr7)