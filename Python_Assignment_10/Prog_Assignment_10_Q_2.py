def SumNatural(No1):

    Sum = 0
    for i in range(1, No1 + 1):
        Sum = Sum + i
    return Sum


def main():

    Value1 = int(input("Enter the user value: "))
    Ans = SumNatural(Value1)

    print("Sum of natural numbers is:", Ans)


if __name__ == "__main__":
    main()