"""Conditionals are comparison symbols: == (equals), != (is not equal to), > (greater than), < (lesser than), >= (greater than or equal to, <= (lesser than or equal to). They are 
used to compare two values but not used for calculation. They will yield a boolean value True or False.
Can be used in if statements to check conditions, together with the operators 'and', which returns a truthy value if two conditions are true, 'or', which returns a truthy value 
when one of two conditions is true, and 'not' which inverts an operand's boolean value """

"""Identity operators ('is' and 'ís not') are used to compare operands in memory, rather than compare values. If the operand refers to the same object, then 'is' will yield True. 
They can also be used in if statements to check operands such as 'None' which is the only 'Nonetype' operand, and the operands True and False themselves, which are both singletons. 
They will check whether a value is exactly that value, and not just if it is a truthy statement. They will identify the exact object."""

"""Short-circuiting in Python is an evaluation behavior where the interpreter stops checking a boolean expression from left to right as soon as the final outcome is guaranteed.
This happens for example when the first condition in an 'or' statement is truthy. The second statement does not need to be evaluated because the or statement is already truthy 
regardless."""

"""'And' takes precedence over 'or'. This means that if 'and' and 'or' are both used in the same statement, then conditions with 'and' are evaluated first. they are grouped together 
within the or statement (like with parentheses in a mathematical equation). This can be changed by using parentheses to give the or statement precedence."""

"""Workshop 5: building a ticket booking calculator. Purpose: learn about booleans, conditionals and if statements"""

# checking whether someone is old enough to watch a movie and for the evening show

base_price = 15
age = 21
seat_type = 'Gold'
show_time = 'Evening'

if age > 17: # only true if age is greater than 17, not equal to 
    print('User is eligible to book a ticket') # User is eligible to book a ticket

if age >= 21: # true if greater than or equal to
    print('User is eligible for Evening shows') # User is eligible for Evening shows
else:
    print('User is not eligible for Evening shows')

# checking whether user is eligibkle for discount

is_member = True
is_weekend = False

discount = 0

if is_member: # checks the truthiness of a statement, does not have to be the value True itself, but True is a truthy value.
    discount = 3
    print('User qualifies for membership discount') # User qualifies for membership discount
else:
    print('User does not qualify for membership discount')

print(f'Discount: {discount:.2f}') # Discount: 3.00

# using multiple conditions

if is_member and age >= 21: # this time, both conditions must be truthy for the whole thing to be truthy
    discount = 3
    print('User qualifies for membership discount') # User qualifies for membership discount
else:
    print('User does not qualify for membership discount')
print(f'Discount: {discount:.2f}')

# using the '==' operator
extra_charges = 0

if show_time == 'Evening': # '==' checks whether two values are equal, while '=' assigns a value to an operand
    extra_charges = 2
    print("Extra charges will be applied") # Extra charges will be applied
else:
    print('No extra charges will be applied')

print(f'Extra charges: {extra_charges:.2f}') # Extra charges: 2.00

# multiple conditions with 'or'
if show_time == 'Evening' or is_weekend: # If one of the two conditions is truthy, then the whole thing is truthy
    extra_charges = 2
    print("Extra charges will be applied") # Extra charges will be applied
else:
    print('No extra charges will be applied')

print(f'Extra charges: {extra_charges:.2f}') # Extra charges: 2.00

# using 'and' and 'or' in the same statement

if age >= 21 or age >= 18 and (show_time != 'Evening' or is_member): # 'and' takes precedence over 'or' unless parentheses are used
    print('Ticket booking condition satisfied')
else:
    print('Ticket booking failed due to restrictions')

# a nested if statement is an if statement within an if statement

if age >= 21 or age >= 18 and (show_time != 'Evening' or is_member):
    print('Ticket booking condition satisfied')

    service_charges = 0
    if seat_type == 'Premium':
        service_charges = 5
    elif seat_type == 'Gold':
        service_charges = 3
    else:
        service_charges = 1
    print(f'Service charges: {service_charges:.2f}') # Service charges: 3.00
    final_price = base_price + service_charges + extra_charges - discount

    print(f'Final price of ticket: {final_price:.2f}') # Final price of ticket: 20.00
else:
    print('Ticket booking failed due to restrictions')
