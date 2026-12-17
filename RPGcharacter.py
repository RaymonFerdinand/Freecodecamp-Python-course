def create_character(name, strength, intelligence, charisma):
    full_dot = '●'
    empty_dot = '○'
    if not isinstance(name, str):
        return 'The character name should be a string'
    
    elif not name: #checks for empty strings, which are falsy objects
        return 'The character should have a name'
    
    elif len(name) > 10:
        return('The character name is too long')

    elif ' ' in name:
        return 'The character name should not contain spaces'
    
    elif not all(isinstance(v, int) for v in (strength, intelligence, charisma)) or any(isinstance(v, bool) for v in (strength, intelligence, charisma)):
        return 'All stats should be integers'

    elif any(v < 1 for v in (strength, intelligence, charisma)):
        return 'All stats should be no less than 1'

    elif any(v > 4 for v in (strength, intelligence, charisma)):
        return 'All stats should be no more than 4'

    elif strength + intelligence + charisma != 7:
        return 'The character should start with 7 points'
    
    else:
        strength_string = 'STR ' + full_dot * strength + empty_dot * (10 - strength)

        intelligence_string = 'INT ' + full_dot * intelligence + empty_dot * (10 - intelligence)

        charisma_string = 'CHA ' + full_dot * charisma + empty_dot * (10 - charisma)

        charstring = f"{name}\n{strength_string}\n{intelligence_string}\n{charisma_string}"

        return charstring

print(create_character('ren', 4, 2, 1))

""" 
output:
ren
STR ●●●●○○○○○○
INT ●●○○○○○○○○
CHA ●○○○○○○○○○
"""
