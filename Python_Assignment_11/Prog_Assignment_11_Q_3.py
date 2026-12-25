def SumDigits(No1):

    Sum = 0

    while No1 > 0:
        Digit = No1 % 10
        Sum = Sum + Digit
        No1 = No1 // 10

    return Sum


def main():

    Value1 = int(input("Enter the value: "))
    Ans = SumDigits(Value1)
    print("Sum of digits is:", Ans)


if __name__ == "__main__":
    main()