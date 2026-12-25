def Binary(No1):

    Bin = ""

    while No1 > 0:
        Digit = No1 % 2
        Bin = str(Digit) + Bin
        No1 = No1 // 2
    return Bin


def main():

    Value1 = int(input("Enter the value: "))
    Ans = Binary(Value1)
    print("Binary equivalent is:", Ans)


if __name__ == "__main__":
    main()