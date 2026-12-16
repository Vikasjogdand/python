num1=int(input("Enter first number:"))

choice=int(input("Enter operation to perform  (1-4):"))

num2=int(input("Enter second number:"))


if choice==1:

    addition=num1+num2

    print("addition is:",addition)

elif choice==2:

    substraction=num1-num2

    print("substraction is:",substraction)

elif choice==3:

    multiplication=num1*num2

    print("multiplication is :",multiplication)

elif choice==4:

   


    if num2!=0:

        division=num1/num2
        
        print("division is :",division)

    else:

         print("cannot divide by zero")

else:
    print("Invalid choices")