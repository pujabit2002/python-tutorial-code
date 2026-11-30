"""
Key properties of sets:-
unordered:- There is no concept of a first or last element;
the order of elements is not guaranteed and
can change.

unique values only:-Sets inherently store only distinct elements,
automatically discarding any duplicates
added

mutable:-You can add or remove items from a set
after it has been created
no indexing:-Elements cannot be accessed by their
position (index) because sets are unordered.


Immutable Elements:-The elements within a set must be
immutable (e.g., strings, numbers, tuples).
Lists or other sets cannot be elements of a
set
"""
my_set={5,5,2,4,5,5,6,5,"Anirudh", "Khurana", 99.99,5}
print(my_set)
print(type(my_set))

#How to create an empty set
#NOTE:-Agar hmme aise empty set banante hai tho wo empty set nhi banta hai balki wo empty dict ban jata hai
sett=set()
print(sett)
print(type(sett))


#HOw to create empty set
sett=set()
print(sett)
print(type(sett))


settts={5,3,5,5,5,9,("kumu", 78, True, 89.3),88,3, "kupu,True"}
print(settts)