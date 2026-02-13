print("Welcome to Simene's Elevator")

MaxFloor = 10
MinFloor = 1
CurrentFloor = 1


while MaxFloor:
    RequestFloor = int (input ("Press any floor"))
    if RequestFloor > CurrentFloor:
        while RequestFloor >= CurrentFloor:
            print(RequestFloor)
            RequestFloor -= 1
        while RequestFloor >= CurrentFloor: