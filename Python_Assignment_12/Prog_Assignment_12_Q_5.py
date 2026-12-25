def List_rev_Numbers(No1):

    Data = []
    for i in range(No1, 0, -1):
        Data.append(i)
    return Data

def main():

    Value1 = int(input("Enter the value: "))
    Ans = List_rev_Numbers(Value1)
    print("Numbers in reverse order are:", Ans)


if __name__ == "__main__":
    main()