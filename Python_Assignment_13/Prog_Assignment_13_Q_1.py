Area_Rectangle = lambda No1, No2 : No1* No2


def main():

    Value1 = float(input("Enter the length: "))
    Value2 = float(input("Enter the width: "))

    Ans = Area_Rectangle(Value1, Value2)

    print("Area of rectangle is:", Ans)


if __name__ == "__main__":
    main()