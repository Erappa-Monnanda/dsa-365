try:
    num = int(input("Enter the number: "))

    if num > 0:
        
        total = 0
        
        for i in range(num + 1):
            total = total + i

        print(f"Total is {total}")
    else:
        print("Enter positive Integer")

except ValueError:
    print("Enter integer")