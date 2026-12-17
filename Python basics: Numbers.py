"""Here i document everything that has to do with the basics of Numbers and working with numbers in Python."""

# Addition, subtraction, multiplication and division works the same way for Integers and floats. if ints and floats are mixed, then result = float
# list of operators: addition: +, subtraction: -, multiplication: *, division: /, floor division: //, raising power: **, modulo division: %
# some explanation: floor division lowers the result of the division to the nearest integer. Modulo division returns the remainder of a division.
# you can use modulated operators (e.g. +=, -=, *=, etc.) to reduce redundancy and not repeat variable names as often.

# Workshop 4: making a bill splitter. Purpose: learn about working with integers and float numbers

running_total = 0

num_of_friends = 4

appetizers = 37.89
main_courses = 57.34
desserts = 39.39
drinks = 64.11

# adding all the variables using the modulated operator '+='

running_total += appetizers + main_courses + desserts + drinks 
print('Total bill so far:', running_total) # 198.73000000000002

#using formatting in f-strings to clean up the result

print(f'Total bill so far: {running_total:.2f}') # Total bill so far: 198.73

 #the tip, obtained using multiplication
tip = running_total * 0.25

print(f'Tip amount: {tip:.2f}') #49.68

# adding tip to total
running_total += tip

print(f"Total with tip: {running_total:.2f}") # Total with tip: 248.41

# dividing the bill between the 4 friends by division
final_bill = running_total/num_of_friends

print(f"Bill per person: {final_bill:.2f}") # Bill per person: 62.10

# the round(value, decimals) function actually rounds the value for further calculation in stead of just displaying it
each_pays = round(final_bill, 2) #Each person pays: 62.1

# using f string formatting to display the number with 2 decimals
each_pays = round(final_bill, 2)
print(f'Each person pays: {each_pays:.2f}') #Each person pays: 62.10

