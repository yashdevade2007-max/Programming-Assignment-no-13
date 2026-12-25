def Binary(a):
    b = 0
    c = 1

    while (a > 0):
        d = a % 2
        b = b + (d * c)
        a = a // 2
        c = c * 10

    print(b)

def main():
    a = int(input("Enter a number : "))

    Binary(a)

if __name__ == "__main__":
    main()