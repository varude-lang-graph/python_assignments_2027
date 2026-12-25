def Grade(No1):

    if No1 >= 75:
        return "Distinction"

    elif No1 >= 60:
        return "First Class"

    elif No1 >= 50:
        return "Second Class"

    else:
        return "Fail"


def main():

    Value1 = float(input("Enter the marks: "))
    Ans = Grade(Value1)

    print("Your Grade is:", Ans)


if __name__ == "__main__":
    main()