def CheckPrime(No1):

    Flag = True

    for i in range(2, No1):
        if No1 % i == 0:
            Flag = False
            break
    return Flag

def main():

    Value1 = int(input("Enter the value: "))
    Ans = CheckPrime(Value1)

    if Ans:
        print("Prime Number")
    else:
        print("Not a Prime Number")

if __name__ == "__main__":
    main()