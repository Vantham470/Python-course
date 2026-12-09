# match - case statement (switch): An alternative to using many 'elif' statement
#                                  Excute some code if a value match 'case'
#                                  Benefits: cleaner and syntax is more readable

# elif statement 
def day_of_week(day):
    if day == 1:
        return "It is Sunday"
    elif day == 2:
        return "It is Monday"
    elif day == 3:
        return "It is Wednesday"
    elif day == 4:
        return "It is Thursday"
    elif day == 5:
        return "It is Friday"
    elif day == 6:
        return "It is saturday"
    else:
        return "Not a valid day"
    
# use match - case
def day_of_week(day):
    match day:
        case 1:
            return "It is Sunday"
        case 2:
            return "It is Monday"
        case 3:
            return "It is Wednesday"
        case 4:
            return "It is Thursday"
        case 5:
            return "It is Friday"
        case 6:
            return "It is saturday"
        case 7:
            return "It is sunday"
        case _:
            return "Not a valid day"
        
print(day_of_week(4))

  # Find weekend day 
def is_weekend(day):
    match day:
        case "Saturday" | "sunday":
            return True
        case "Monday" | "Tuesday" | "Wednesday" | "Thurday" | "Friday":
            return False
        case _:
            return False
    
print(is_weekend("pizza"))
        
