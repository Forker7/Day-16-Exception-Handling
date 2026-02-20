while True:
    try:
        n = int(input("Enter a number:"))
        while n%2 == 0:
            print("Bye!")

    except ValueError as ex:
        print("INVAID")



