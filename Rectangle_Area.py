def Area(a, b):
    c = a * b

    print("Area of Rectangle is :", c)

def main():
    a = float(input("Enter length : "))
    b = float(input("Enter width : "))

    Area(a, b)

if __name__ == "__main__":
    main()