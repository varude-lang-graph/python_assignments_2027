def Count_Digits(No1):

    Count = 0

    while No1 > 0:
        No1 = No1 // 10
        Count = Count + 1
    return Count


def main():

    Value1 = int(input("Enter the value: "))
    Ans = Count_Digits(Value1)

    print("Count of digits is:", Ans)


if __name__ == "__main__":
    main()