Congrats_message = input("Enter Congratulations message:")
revText = Congrats_message[::-1]
print("1.Lowercase\n2.Uppercase\n3.Backwards")
choice = int(input("Choose action to message: "))
if choice == 1:
    print(Congrats_message.lower())
if choice == 2:
    print(Congrats_message.upper())
if choice == 3:
    print(revText)
