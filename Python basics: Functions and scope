"""Python has in built functions such as int(), float(), etc, but you can also define your own functions with a def statement. Also always use a return statement at the end, as 
the default return value is None."""

"""Python has several scope rules. Values defined in global scope can be read by the entire code, including within user defined functions. However, variables defined within functions
are written in local scope, and can only be read inside that function."""

# Workshop: Building a kitchen inventory tracker. Purpose: learn to work with functions

available_eggs = 1
available_flour = 2
available_sugar = 3

def check_kitchen_stock():
    total_items = available_eggs + available_flour + available_sugar
    print(f'The kitchen has {total_items} total items:')
    print(f'- {available_eggs} eggs')
    print(f'- {available_flour} flour')
    print(f'- {available_sugar} sugar')

check_kitchen_stock()

#output: The kitchen has 6 total items:
# - 1 eggs
# - 2 flour
# - 3 sugar

def use_eggs(available_eggs, eggs_to_use):
    pass #the pass keyword ends the function code without returning a syntax error.

# checking the eggs
def use_eggs(available_eggs, eggs_to_use):
    
    if eggs_to_use > available_eggs:
        print('The kitchen does not have enough eggs.')
        return available_eggs
    
    print(f'{eggs_to_use} egg(s) used out of {available_eggs} available.')
    
    return available_eggs - eggs_to_use

use_eggs(available_eggs, 1) # 1 egg(s) used out of 1 available

#this function calls the previous function to see if you can make a fried egg
def make_fried_egg(available_eggs):
    has_enough_eggs = available_eggs >= 1

    if has_enough_eggs:
        available_eggs = use_eggs(available_eggs, 1)
        print('Made a fried egg. Yummy!')
    else:
        print('Could not make a fried egg. Not enough eggs!')
    return available_eggs

available_eggs = make_fried_egg(available_eggs) # I made a fried egg, and the available egg is now 1 less

check_kitchen_stock() 

#output: The kitchen has 5 total items:
# - 0 eggs
# - 2 flour
# - 3 sugar
