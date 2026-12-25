def Perfect(a):
    b = 0

    for i in range(1, a):
        if (a % i == 0):
            b = b + i

    if (a == b and a > 0):
        print("Perfect Number")
    else:
        print("Not a Perfect Number")

def main():
    a = int(input("Enter a number : "))
    Perfect(a)

if __name__ == "__main__":
    main()