# This is a simple program to demonstrate the use of tuples in Python
#tuple is a collection which is ordered and unchangeable. In Python tuples are written with round brackets.
tuplex = (0,1,2,3,4,5,6)
print(tuplex)
#different values stored in a tuple
tuplex = ('hahahahah',False,1,2,3,4,5,6)
print(tuplex)
#append a value to a tuple
tuplex = tuplex + (9,)
print(tuplex)
#length of tuple
tuple_1 = (1,2,3,4,5,6,4,6,6)
print(len(tuple_1))
#count of tuple
print(tuple_1.count(6))
#slice tuple
slice_tuple = tuple_1[3:5]
print(slice_tuple)