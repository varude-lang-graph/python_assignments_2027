

#def divisible(No1):
 #   Result = (No1 % 3 == 0) and (No1 % 5 == 0)
  #  return Result

# As expression was reduced to single line using lambda 

divisible = lambda No1: (No1 % 3 == 0) and (No1 % 5 == 0)

def main():
    Value1 = int(input("Enter the user value : "))
    Ans = divisible(Value1)

    if Ans == True:
        print("Divisible by 3 and 5")
    else:
        print("Not Divisible by 3 and 5")

if __name__ == "__main__":
    main()