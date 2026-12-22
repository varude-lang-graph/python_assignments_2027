def Factorial(No1):

    Fact = 1
    for i in range(1, No1 + 1):
        Fact = Fact * i

    return Fact


def main():

    Value1 = int(input("Enter the value: "))
    Ans = Factorial(Value1)

    print("Factorial is:", Ans)


if __name__ == "__main__":
    main()