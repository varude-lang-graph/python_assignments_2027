def ReverseNumber(No1):

    Reverse = 0

    while No1 > 0:
        Digit = No1 % 10
        Reverse = (Reverse * 10) + Digit
        No1 = No1 // 10
    return Reverse


def main():

    Value1 = int(input("Enter the value: "))
    Ans = ReverseNumber(Value1)
    print("Reverse of the number is:", Ans)


if __name__ == "__main__":
    main()