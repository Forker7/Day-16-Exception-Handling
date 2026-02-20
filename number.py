try:
    number = int(input("Enter a number: "))
    print("The number entered by you is ",number)

except ValueError as ex:
    print("Exception: ",ex)