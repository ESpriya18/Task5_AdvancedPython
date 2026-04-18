

#Question1---> filter the adults people name using filter & map

people = [
    {"name": "Priya", "age": 17},
    {"name": "Pranish", "age": 20},
    {"name": "Pavish", "age": 15},
    {"name": "Thiru", "age": 22},
    {"name": "Bhuvanesh", "age": 25},
]

people_under_age = filter (lambda person: person['age'] >= 18, people)

adult_people = list(map(lambda person: person['name'], people_under_age))

print(adult_people)

#------------------  

#Question2:---->calculate the product of all the numbers in the list using reduce function and a lambda expression

from functools import reduce
numbers = [1, 2, 3, 4, 5]
product = reduce(lambda x, y: x * y, numbers)
print(product)

#-------------------

#Question3:--->List comprehension to check even numbers in a list

numbers = [1, 2, 3, 4, 5, 6]
is_even = lambda x: x % 2 == 0
squares_of_even_numbers = [x**2 for x in numbers if is_even(x)]
print(squares_of_even_numbers)

#-------------------

#Question4:---->to check if the given string is a number using lambda function

is_number = lambda s: s.replace('.', '', 1).replace('-', '', 1).isdigit()
print(is_number("123"))    
print(is_number("-45"))     
print(is_number("3.14"))    
print(is_number("12a"))  

#--------------------

#Question5:---->to extarct the year ,month and day from a datetime using lambda function

from datetime import datetime
dt = datetime.now()
extract = lambda d: (d.year, d.month, d.day)
result = extract(dt)
print(result)

#---------------------

#Question6:----->to generate a fibonacci series upto n terms using lambda function

fib = lambda n: (
    (lambda f: [f(f, i) for i in range(n)])
    (
        lambda f, x: x if x <= 1 else f(f, x-1) + f(f, x-2)
    )
)

print(fib(7))

#-----------------