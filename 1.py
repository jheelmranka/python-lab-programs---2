#using map()- square of numbers
#program to find squares of numbers using map()

numbers = [1,2,3,4,5]
square = list(map(lambda x:x**2,numbers))
print("Orignal List:",numbers)
print("Squares:",square)
