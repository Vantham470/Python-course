# default = A default value for certain parameters
#           default is used what that argument is omitted
#           make your function more flexuble, reduces # of arguments
#           1. positional, 2. DEFAULT, 3. keyword, 4. arbitrary

def net_price(list_price, discount=0, tax=0.05):
    return list_price * (1 - discount) * (1 + tax)

# print(net_price(600))
# print(net_price(500, 0.1, ))
print(net_price(500, 0.1, 0))

# default = A default value for certain parameters
#           default is used what that argument is omitted
#           make your function more flexible, reduces # of arguments
#           1. positional, 2. DEFAULT, 3. keyword, 4. arbitrary

import time
def count(start, end): # non- default argument (start=0, end+1)
 #                       change it to (end, start=0)
    for x in range(start, end+1):
        print(x)
        time.sleep(1)
    print("DONE!")

count(0, 15) # or count(15) for non- def
# count(30, 15) or we can change to start with 15


