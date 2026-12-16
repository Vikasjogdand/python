year=int(input("Enter year to check whether year is leap year or not "))

if(year%400==0):
    print(year,"this year is a leap year")

elif(year%100==0):
    print(year,"this year is not a leap year")

elif(year%4==0):
    print(year,"this year is a leap year")

else:
    print(year,"this year is not leap year") 