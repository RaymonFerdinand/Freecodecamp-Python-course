"""the following function calculates the final price based on an initial price and a discount, which is a percentage of the price."""

def apply_discount(price, discount):
    
    if not isinstance(price, (int, float)): # isinstance() checks the type (either int or float then it is true)
        return 'The price should be a number'
    
    elif not isinstance(discount, (int, float)):
        return 'The discount should be a number'
    
    elif price <= 0:
        return 'The price should be greater than 0'
    
    elif discount < 0 or discount > 100:
        return 'The discount should be between 0 and 100'
    
    else:
        final_discount = price * (discount/100)
    
        return price - final_discount

x = apply_discount(74.5, 20)

print(x)

