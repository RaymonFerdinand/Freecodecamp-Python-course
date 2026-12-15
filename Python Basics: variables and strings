"""Here I document everything I have learned for the freecodecamp python course under 'Python Basics' which has to do with variables and strings. All the code with explanations are documented here. 
The certification projects and labs will get their own coding file"""

# Workshop 1: printing a report card. Purpose: learn about data types and checking types

name = 'Alice'
print(name, type(name)) # the 'type' function checks the datatype of a variable
# output should be 'Alice <class 'str'>'

is_student = True
print(is_student, type(is_student))

age = 20
print(age, type(age))

score = 80.5
print(isinstance(score, float))
print(score, type(score))
# isinstance() checks if the var is a certain type, in this case, score is a floating point number, so it is True.

"""strings"""

# workshop 2: building an employee profile generator. Purpose: learning how to concatenate and index strings

# concatenating with the + sign should become 'John Doe', note the extra string with only a space, concatenating does not create spaces
first_name = 'John'
last_name = 'Doe'
full_name = first_name + ' ' + last_name 

# can also concatenate with '+=', (or *= can also be used). To concatenate other variables, such as integers, the 'str()' function should be used
address = '123 Main Street'
address += ', Apartment 4B'
employee_age = 28
employee_info = full_name + ' is ' + str(employee_age) + ' years old'
print(employee_info)

experience_years = 5
experience_info = 'Experience: ' + str(experience_years) + ' years'
print(experience_info)

# f-strings make the process a lot quicker, easier and more elegant. Here, you don't need to convert any variables, you just insert with {}.
position = 'Data Analyst'
salary = 75000
employee_card = f'Employee: {full_name} | Age: {employee_age} | Position: {position} | Salary: ${salary}'
print(employee_card)

#Indexing is indicated with [start:stop] where the index includes the start position but not the stop position

employee_code = 'DEV-2026-JD-001'

department = employee_code[0:3]
print(department) #should give: 'DEV'

year_code = employee_code[4:8]
print(year_code) #should give '2026'

initials = employee_code[9:11]
print(initials) #should give 'JD'

#negative indexing will count the string the opposite way. -1 is the last character and so on. You can omit the start or stop to go from beginning to end.
last_three = employee_code[-3:]
print(last_three) #should give '001'

"""string methods"""

#Workshop 3: building an employee profile validator. Perpose: learn to use string methods

email = 'alice.johnson@company.com'

#the .find() method will find the position of a character in a string. If it doesn't exist, it will print '-1'

at_position = email.find('@') 

print(f'Position of @: {at_position}') #should give 'Position of @: 13'

username = email[:at_position] # you can use the variable name for indexing
print(f'Username: {username}') # should give 'Username: alice.johnson'

#use the 'in' keyword to look for specific elements within a variable.
has_at = '@' in email # gives a boolean value

print(f'Has @ symbol: {has_at}')

#the .title() method capitalizes the first letter of each string elemet word
# '.strip()' removes whitespace 

messy_name = '  sARaH dAVis  '

clean_name = messy_name.strip().title()

print(f'Cleaned name: {clean_name}') #should give 'Cleaned name: Sarah Davis'
