leds=int(input("Enter leds electricity consumption :" ))

geyser=int(input("Enter geyser electricity consumotion:"))

other=int(input("Enter other appliances electricity consumption:"))

Total=leds+geyser+other


if(Total<=100):
    bill=Total*5

    print("Total Electricity bill:",bill)

elif(Total>100 and Total<=200 ):
    bill=Total*8
    print("Total Electricity bill:",bill)

else:
    bill=Total*10
    print("Total Electricity bill:",bill)
