# keyword arguments = an argument procceded by indentifier
#                     help with readability 
#                     order of arguments doesn't matter
#                  1. positional 2. default 3. KEYWORD 4. arbitrary

# python keyword = (
# if, else, elif, for, while, def, return, class,
# import,from,
# True,False,None,and,or,not
# )
# how to see al keywords python
# import keyword
# print(keyword.kwlist)


def hello(greeting, title, first, last):
    print(f"{greeting} {title} {first} {last}")

hello("Hello", "Prime", "Thieng", "Vanntham")
# Or we can change the value place [ 'hello("Hello", title ="Prime", last ="Vanntham", first="Thieng") ']
# what ever you want 

for x in range(1, 5):
    print(x, end=" ") # use (end=" ") for straight line or space 
#                      wihtout space no need to space in (end="")

print("1", "2", "3", "4", "5", sep="-") # add dashes (-)


# function to generate phone number

def get_phone(country, area, first, last):
    return f"{country}--{area}--{first}--{last}"

phone_num = get_phone(country=855, area=089, first=427, last=847)

print(phone_num)

