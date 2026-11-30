nums={40,10,30,20,50}
print(len(nums))
print(min(nums))
print(max(nums))
print(sum(nums))
num1={2,1,5,2,6,3,4}
#The sorted() function returns a new list containing all elements from the set in sorted order. It does not modify the original set.
"""
Note: sorted() always returns a list. If you need the result to be a set again, the data is already deduplicated, so a list is usually the desired output 
anyway.
"""
print(sorted(nums))
print(sorted(nums, reverse=True))



#Sets can also be easily converted to and from other iterable types like lists and tuples, facilitating data manipulation.
my_list=[1,2,3,2,1]
my_set=set(my_list)
print(my_set)

my_list1=[1,2,6,3,4,1,2]
my_set1=set(my_list1)
back_list=list(my_set1)
print(back_list)
my_tuple1=tuple(my_set1)
print(my_tuple1)
