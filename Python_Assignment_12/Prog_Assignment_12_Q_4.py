def List_Numbers(No1):

    Data = []
    for i in range(1, No1 + 1):
        Data.append(i)
    return Data

def main():

    Value1 = int(input("Enter the value: "))
    Ans = List_Numbers(Value1)
    print("Numbers are:", Ans)

if __name__ == "__main__":
    main()