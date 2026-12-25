def Grade(a):

    if (a >= 75):
        print("Distinction")
    elif (a >= 60):
        print("First Class")
    elif (a >= 50):
        print("Second Class")
    else:
        print("fail")
        
def main():
    a = float(input("Enter marks : "))

    Grade(a)

if __name__ == "__main__":
    main()