
import sys

def information(No1):
    data_type = type(No1)
    address = id(No1)
    size = sys.getsizeof(No1)

    return data_type, address, size


def main():
    Value1 = input("Enter the user value : ")
    data_type, address, size = information(Value1)
    print("The data type is: ",data_type)
    print("The memory address is:", address)
    print("The size in bytes is:", size)

if __name__ == "__main__":
    main()