original_username="vikas"

original_password="8788"



username=input("Enter your username :").strip()

password=(input("Enter your password :"))


if(username==original_username and password==original_password):
    print("login successfully")


else:
    print("wrong password")