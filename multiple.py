try:
    num1,num2 = eval((input("Enter two number and separte numbers with comma: ")))
    result = num1/num2

except ValueError as ex:
    print("Exception:",ex)

except ZeroDivisionError as ex:
    print("Exception:",ex)

except SyntaxError as ex:
    print("Exception:",ex)

else:
    print("Everything WORKED RIGHT!🥳🎉","Result: ",result)

finally:
    print("BYEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEE!")
