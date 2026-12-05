# Exercise 1
string_one = 'Thirty'
string_two = 'Days'
string_three = 'Of'
string_four = 'Python'
space = ' '
print(string_one + space + string_two + space+ string_three + space + string_four)

# Exercise 2
string_one = 'Coding'
string_two = 'For'
string_three = 'All'
space = ' '
print(string_one + space + string_two + space + string_three)

# Exercise 3
company = 'Coding For All'

# Exercise 4
print(company)

# Exercise 5
print(len(company))

# Exercise 6
print(company.upper())

# Exercise 7
print(company.lower())

# Exercise 8
print(company.capitalize())
print(company.title())
print(company.swapcase())

# Exercise 9
first_word = company[0:6]
print(first_word)

# Exercise 10
print(company.find('Coding'))

# Exercise 11
print(company.replace('Python', 'Coding'))

# Exercise 12
print(company.replace('Python', 'Coding'))

# Exercise 13
print(company.split(' '))

# Exercise 14
words = 'Facebook, Google, Microsoft, Apple, IBM, Oracle, Amazon'
print(words.split(','))

# Exercise 15
print(company[0])

# Exercise 16
print(company.rfind('l'))

# Exercise 17
print(company[10])

# Exercise 18
phrase_one = 'Python For Everyone'
words = phrase_one.split()
acronym = words[0][0] + words[1][0] + words[2][0]
print(acronym)

# Exercise 19
phrase_two = 'Coding For All'
words = phrase_one.split()
acronym = words[0][0] + words[1][0] + words[2][0]
print(acronym)

# Exercise 20
print(company.find('C'))

# Exercise 21
print(company.find('F'))

# Exercise 22
print(company.rfind('l'))

# Exercise 23
sentence = 'You cannot end a sentence with because because because is a conjunction'
sub_string = 'because'
print(sentence.index(sub_string))

# Exercise 24
print(sentence.rindex(sub_string))

# Exercise 25
print(sentence[31:54])

# Exercise 26
print(sentence.index('because'))

# Exercise 27
print(sentence[31:54])

# Exercise 28
print(company.startswith('Coding'))

# Exercise 29
print(company.endswith('Coding'))