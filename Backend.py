# Problem 1: Remove Duplicates from an Unsorted Linked List
# Description:
# Given the head node of an unsorted singly linked list, delete duplicate values
# from the list so that only distinct values remain.(Keep only the first occurrence
# of each value)
# Example:
# Input: 1 -> 2 -> 3 -> 3 -> 4 -> 4 -> 2 -> 1 -> 1 -> null
# Output: 1 -> 2 -> 3 -> 4 -> null
# Requirements:
# ●
# Method 1: Achieve O(N) time complexity, where N is the length of the
# list.
# ●
# Method 2: Achieve O(1) extra space complexity.


def method_1(head):
    #record occurred value
    visited_v = set()

    now = head
    prev = None

    while now is not None:
        #occurred
        if now.val in visited_v:
            prev.next = now.next
        #new value
        else:
            prev = now
            visited_v.add(now.val)
        now = now.next
    return head
#time: O(N)
#Space: O(N)
#N: length of the linked list


def method_2(head):
    curr = head
    while curr is not None:
        checked = curr
        while checked.next is not None:
            if checked.next.val == curr.val:
                checked.next = checked.next.next
            else:
                checked = checked.next
        curr = curr.next
    return head
#time: O(N^2)
#Space: O(1)
#N: length of the linked list

    




# Problem 2: Longest Subarray with Sum Equal to K
# Description:
# Given an unsorted array arr consisting of positive integers, and a positive
# integer k, find the length of the longest subarray whose elements sum up to
# exactly k.
# Example:
# Input: arr = [1, 2, 1, 1, 1], k = 3
# Output: 3
# Explanation: The longest subarray with sum = 3 is [1, 1, 1], so the answer
# is 3.

def find_max_length(arr, k):
    max_length = 0
    l = 0
    #sum(arr[l:r+1])
    curr_sum = 0
    for r in range(len(arr)):
        curr_sum += arr[r]
        #bigger than k, move l
        while curr_sum > k:
            curr_sum -= arr[l]
            l += 1
        #valid subarray
        if curr_sum == k:
            max_length = max(max_length, r-l+1)
    return max_length

#time: O(N)
#Space: O(1)
#N: length of arr
        
