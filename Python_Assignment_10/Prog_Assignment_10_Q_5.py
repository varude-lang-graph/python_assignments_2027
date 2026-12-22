def OddNumbers(No1):

    Data = []
    for i in range(1, No1 + 1):
        if i % 2 != 0:
            Data.append(i)
    return Data


def main():

    Value1 = int(input("Enter the value: "))
    Ans = OddNumbers(Value1)

    print("Odd numbers till given value are:", Ans)


if __name__ == "__main__":
    main()