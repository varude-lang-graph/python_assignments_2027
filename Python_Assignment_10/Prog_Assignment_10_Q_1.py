
def Multiplication(No1):

    Data = []

    for i in range(No1, (No1 * 10) + 1, No1):
        No = i
        Data.append(No)
    return Data


def main():

    Value1 = int(input("Enter the value: "))
    Ans = Multiplication(Value1)

    print("Multiplication table is:", Ans)


if __name__ == "__main__":
    main()