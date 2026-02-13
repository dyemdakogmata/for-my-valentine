print("Welcome to Simene's Elevator")

MaxFloor = 10
MinFloor = 1
CurrentFloor = 1

RequestFloor = int (input ("Press any floor"))
i=0
if CurrentFloor < RequestFloor:
    while i == RequestFloor :
        print(i)
        i+=1