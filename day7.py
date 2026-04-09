# # input {"C":3,"B":2,"C":1}
# # output(assending by key):{"A":1,"B":2,"A":1}
# # (decending by value):{"C":3,"B":2,"C":1}
# data = {"C":3, "B":2, "A":1}
# # Ascending by key
# asc_key = dict(sorted(data.items()))
# print("Ascending by key:", asc_key)
# # Descending by value
# desc_value = dict(sorted(data.items(), key=lambda x: x[1], reverse=True))
# print("Descending by value:", desc_value)
#===================================================
# # Remove all element from a dictionary
# data={"A":1,"B":2,"C":3}
# data.clear()
# print(data)
#====================================================
# # Count the  number of non-empty values in a dictionary
# # que:write a function to count the number of non-empty (non-null) values in a dictionary
# # input={"A":1,"B":"","C":3,"D":None,"E":Five}
# d = {"a": 1, "b": "", "c":3,"d": None, "e": "five"}
# count = 0
# for i in d.values():
#     if i:
#         count += 1

# print(count)
# ======================================================
# # find thee biggest number
# def findBiggestNumber(array):   
#     firstValue = array[0]
#     for i in range(1,len(array)):
#         if array[i]>firstValue:
#             firstValue=array[i]
#     return firstValue
# array=[2,4,5,6,7,1,9,3,4,5,6]
# print(findBiggestNumber(array))
# =========================================================
# s = input("Enter string: ")
# special = ['@', '#', '!', '"']
# count = 0
# for ch in s:
#     if ch in special:
#         count += 1
# print("Output:", count)
# ===========================================================
# import math
# n = int(input())
# arr = list(map(int, input().split()))
# count = 0
# for num in arr:
#     root = int(math.sqrt(num))
#     if root * root == num:
#         count += 1
# print(count)
# ================================================================
# var = 'gasgs54@vscsdls'
# count = 0
# for i in var:
#     z = ord(i)   # typecast in  # print(z)
#     if z >= 97 and z <= 122:
#         continue
#     elif z >= 48 and z <= 57:
#         continue
#     else:
#         count += 1
# print(count)
# ================================================================
# def linearSearch(array,target):
#     for i in range(len(array)):
#         if array[i] == target:
#             return i
#     return -1
# array=[1,2,3,4,5,6,7,8,9]
# target=5
# result=linearSearch(array,target)
# if result == -1:
#     print("Not Found")
# else:
#     print("Element found at index no",result)        
# ================================================================
# def binarySearch(array, target):
#     start = 0
#     end = len(array)-1
#     while start <=end:
#         mid = start+end
#         if array[mid] == target:
#             return mid
#         elif array[mid] < target:
#             start = mid+1
#         else:
#             end = mid-1
#     return -1

# sortedArray = [1,2,3,4,5,6,7,8,9]
# target = 55
# result = binarySearch(sortedArray, target)
# if result == -1:
#     print("Not found")
# else:
#     print("Element found at index no ")