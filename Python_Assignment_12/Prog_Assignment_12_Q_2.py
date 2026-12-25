def factors(No1):

    Data = []
    for i in range(1, No1 + 1):
        if No1 % i == 0:
            Data.append(i)
    return Data


def main():

    Value1 = int(input("Enter the value: "))
    Ans = factors(Value1)
    print("Factors of", Value1, "are:", Ans)


if __name__ == "__main__":
    main()