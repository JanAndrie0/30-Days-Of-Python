#30 days of python: Day 4

#String Concatenation
first_name = 'John Andrei'
last_name = 'Guiang'
space = ' '
full_name = first_name + space + last_name
print(full_name)
print(len(first_name))
print(len(last_name))
print(len(first_name) > len(last_name))
print(len(full_name))

#Escape Sequences in Strings
print('I hope everyone is enjoying the Python Challenge, \nAre you?')
print('Days\tTopics\tExercises')
print('Day 1\t5\t5')
print('Day 2\t6\t20')
print('Day 3\t5\t23')
print('Day 4\t1\t35')
print('This is a backslash symbol (\\)')
print('In every programming language it starts with \"Hello, World\"')

#String formatting

# Strings only
first_name = 'John Andrei'
last_name = 'Guiang'
language = 'Python'
formatted_string = 'I am %s %s. I teach %s' %(first_name, last_name, language)
print(formatted_string)

#Strings and numbers
radius = 10
pi = 3.14
area = pi * radius ** 2
formatted_string = 'The area of circle with a radius %d is %.2f.' %(radius, area)

python_libraries = ['Django', 'Flask', 'NumPy', 'Matplotlib', 'Pandas']
formatted_string = 'The following are python libraries:%s' %(python_libraries)
print(formatted_string)

# New Style String Formatting (str.format)
first_name = 'John Andrei'
last_name = 'Guiang'
language = 'Python'
formatted_string = 'I am {} {}. I teach {}'.format(first_name, last_name, language)
print(formatted_string)
a = 4
b = 3

print('{} + {} = {}'.format(a, b, a + b))
print('{} - {} = {}'.format(a, b, a - b))
print('{} * {} = {}'.format(a, b, a * b))
print('{} / {} = {:.2f}'.format(a, b , a / b))
print('{} % {} = {}'.format(a, b, a % b))
print('{} // {} = {}'.format(a, b, a // b))
print('{} ** {} = {}'.format(a, b, a ** b))

# Strings and numbers
radius = 10
pi = 3.14
area = pi * radius ** 2
formatted_string = 'The are of a circle with a radius {} is {:.2f}.' .format(radius, area)
print(formatted_string)

# String Interpolation / f-Strings 
a = 4
b = 3
print(f'{a} + {b} = {a + b}')
print(f'{a} - {b} = {a - b}')
print(f'{a} * {b} = {a * b}')
print(f'{a} / {b} = {a / b:.2f}')

# Python Strings as Sequences of Characters 
language = 'Python'
a,b,c,d,e,f = language
print(a)
print(b)
print(c)
print(d)
print(e)
print(f)

# Accessing Characters in Strings by Index
language = 'Python'
first_letter = language[0]
print(first_letter)
second_letter = language[1]
print(second_letter)
last_index = len(language) - 1
last_letter = language[last_index]
print(last_letter)

language = 'Python'
last_letter = language[-1]
print(last_letter)
second_last = language[-2]
print(second_last)

# Slicing Python Strings
first_three = language[0:3]
print(first_three)
last_three = language[3:6]
# Another way
last_three = language[-3:]
print(last_three)