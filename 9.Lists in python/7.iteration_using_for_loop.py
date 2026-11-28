
nums=[2, 4, 23, 26, 49, 59, 20, 46, 59, 89]
n=len(nums)
for i in range(0,n):
    print(nums[i], end=" ")
print()

#
nums=[2, 4, 23, 26, 49, 59, 20, 46, 59, 89]
n=len(nums)
total=0
for i in range(0,n):
    total=total+nums[i]
print(total)
print()


#
lst=[2,4,6,8,1,3,5]
n=len(lst)
for i in range(n-1,-1,-1):
    print(lst[i],end=" ")

#
nums=[2, 4, 23, 26, 49, 59, 20, 46, 59, 89]
for i in nums:
    print(i,end=" ")
print()

#
nums=[2, 4, 23, 26, 49, 59, 20, 46, 59, 89]
total=0
for num in nums:
    total=total+num
print(total)


#
nums=[2, 4, 23, 26, 49, 59, 20, 46, 59, 89]
for num in nums[::-1]:
    print(num,end=" ")