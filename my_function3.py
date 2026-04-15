# This function checks the rating and return a category

def check_rating(rating):
    if rating >= 8:
        return " Excellent "
    elif rating >= 5:
        return " Good "
    else:
        return " Average "

# Testing the functions

print(check_rating(9.0))
print(check_rating(6.7))
print(check_rating(3.5))