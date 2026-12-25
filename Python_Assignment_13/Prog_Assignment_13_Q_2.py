
Area_Circle = lambda No1: 3.14 * No1 * No1

def main():

    Value1 = float(input("Enter the radius: "))

    Ans = Area_Circle(Value1)

    print("Area of circle is:", Ans)


if __name__ == "__main__":
    main()