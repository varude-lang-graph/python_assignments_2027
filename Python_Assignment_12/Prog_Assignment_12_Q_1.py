def ChkVowel(Character):

    if Character in ('a', 'e', 'i', 'o', 'u'):
        return True
    else:
        return False

def main():

    Value1 = input("Enter the character: ")
    Ans = ChkVowel(Value1.lower())

    if Ans:
        print("Vowel")
    else:
        print("Consonant")


if __name__ == "__main__":
    main()