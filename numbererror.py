try:
    num = int(input("Type a number: "))
    print("Your number is:",num)

except ValueError as ex:
    print("Exception:",ex)