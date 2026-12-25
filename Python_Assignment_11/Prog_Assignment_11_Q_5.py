
def CheckPalindrome(No1):

    Temp = No1
    Rev = 0

    while No1 > 0:
        Digit = No1 % 10
        Rev = (Rev * 10) + Digit
        No1 = No1 // 10

    if Temp == Rev:
        return True
    else:
        return False

def main():

    Value1 = int(input("Enter the value: "))
    Ans = CheckPalindrome(Value1)
    if Ans:
        print("Palindrome")
    else:
        print("Not a Palindrome")


if __name__ == "__main__":
    main()