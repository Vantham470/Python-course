# 2D collection 

groceries = [("BMW", "LAMBO", "FERRARI", "BUGATTI"),
             ("VASPA", "SCOOPI", "PG-1", "DIO", "CLICK"),
             ("KAWASAKI NINJA H2R", "BMW S1000RR", "DUCATI PANIGLE V4")]


for collection in groceries:
    for transportations in collection:
        print(transportations, end=" ")
    print()
