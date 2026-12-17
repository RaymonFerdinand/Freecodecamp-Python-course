"""creating a travel weather planner. If the distance is 0, it is a falsy value and the program will return 'False', if the distance is smaller than 1 mile
it will return True if it is not raining. If the distance is greater than 1 mile, but smaller than 6, there will only be travel if there is a bike and it is not raining.
If the distance is greater than 6 miles, then there will only be travel if there is a car or ride share app, regardless of whether it rains or not."""

# user story 1: defining the variablers

distance_mi = 6.5 # distance in miles
is_raining = True # is it raining?
has_bike = False
has_car = True
has_ride_share_app = False

# defining the conditional statements

if distance_mi == 0: # check for if distance_mi is 0, which is falsy
    print ('False')
    
elif distance_mi <= 1:
    if not is_raining:
        print('True')
    else:
        print('False')

elif distance_mi > 1 and distance_mi <= 6:
    if has_bike and not is_raining:
        print('True')
    else:
        print('False')

else:
    if has_car or has_ride_share_app:
        print('True')
    else:
        print('False')
