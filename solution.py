blockNumber = 200
currentResistance = 3*(2**(blockNumber-1))


for i in range(blockNumber-2,-1,-1):
    print(f"i is {i}")
    currentResistance = (currentResistance * (2**i))/(currentResistance + (2**i))
    print(f"Current resistance is {currentResistance} ")
    currentResistance = currentResistance + 2*(2**i)

    
print(currentResistance)