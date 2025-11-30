while True:
    # إدخال الرقمين
    num1 = int(input("Enter the first number: "))
    num2 = int(input("Enter the second number: "))

    # التحقق من الإشارة (سالب أو موجب)
    if num1 >= 0:
        print(f"{num1} is Positive")
    else:
        print(f"{num1} is Negative")

    if num2 >= 0:
        print(f"{num2} is Positive")
    else:
        print(f"{num2} is Negative")

    # إدخال المشغل
    operator = input("Enter an operator (+, -, *, /, **): ")

    # العمليات
    if operator == "+":
        print("Result:", num1 + num2)
    elif operator == "-":
        print("Result:", num1 - num2)
    elif operator == "*":
        print("Result:", num1 * num2)
    elif operator == "/":
        if num2 != 0:
            print("Result:", num1 / num2)
        else:
            print("Error: Cannot divide by zero")
    elif operator == "**":
        print("Result:", num1 ** num2)
    else:
        print("Invalid operator")

    # مقارنة الرقمين
    print("\nComparing numbers:")
    if num1 > num2:
        print(f"{num1} is greater than {num2}")
    elif num1 < num2:
        print(f"{num1} is smaller than {num2}")
    else:
        print("Both numbers are equal")

    # خيار إعادة العملية
    again = input("\nDo you want to perform another operation? (y/n): ").lower()
    if again != "y":
        print("Program ended.")
        break
