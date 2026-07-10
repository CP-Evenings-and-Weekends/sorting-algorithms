# Pick a convention: do these functions return a new list, or sort in place?
# Document your choice here, and be consistent across all three.

# **** MY GROUP DIDN'T GET A CHANCE TO START WORKING ON THIS ONE.
# **** WE DISCUSSED IT OVER FIRST AND THEN WE GOT THE ACTUAL CODE/FUNCTION FOR EACH AND ADDED IT TO THIS FILE
#

#Psuedo code bubble_sort here:
# Declare my function using same name Bubble_sort
# It will take 1 parameter (arr)


# My Own Version of Bubble_sort here:
def bubble_sort(arr):
    num_of_index = len(arr)
    pass
    

# def bubble_sort(arr):
#     n = len(arr)
#     for i in range(n):
#         swapped = False
        
#         for j in range(0, n - i - 1):
#             if arr[j] > arr[j + 1]:
#                 arr[j], arr[j + 1] = arr[j + 1], arr[j]
#                 swapped = True
                
                
#         if not swapped:
#             break
            
#     return arr



# def insertion_sort(arr):
#     for i in range(1, len(arr)):
#         key = arr[i]
#         j = i - 1
#         while j >= 0 and arr[j] > key:
#             arr[j + 1] = arr[j]
#             j -= 1
#         arr[j + 1] = key
#     return arr





# def merge_sort(arr):
#     if len(arr) <= 1:
#         return arr

#     mid = len(arr) // 2
#     left_half = arr[:mid]
#     right_half = arr[mid:]

#     left_sorted = merge_sort(left_half)
#     right_sorted = merge_sort(right_half)

#     return merge(left_sorted, right_sorted)




# def merge(left, right):
#     sorted_arr = []
#     i = j = 0

#     while i < len(left) and j < len(right):
#         if left[i] <= right[j]:
#             sorted_arr.append(left[i])
#             i += 1
#         else:
#             sorted_arr.append(right[j])
#             j += 1

#     sorted_arr.extend(left[i:])
#     sorted_arr.extend(right[j:])

#     return sorted_arr

