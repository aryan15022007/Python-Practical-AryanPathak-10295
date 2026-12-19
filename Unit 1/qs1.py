
# Name: Aryan Pathak
# Roll No: 10295
# Unit: 1
# Question: 1.1

while True:
    print("\n1. Prime Factors and Prime Check")
    print("2. Armstrong and Palindrome")
    print("3. GCD and LCM")
    print("4. Numeric Pyramid")
    print("5. Future Option")
    print("0. Exit")

    ch = input("Enter choice: ")

    if not ch.isdigit():
        print("Invalid input!")
        continue

    ch = int(ch)

    if ch == 0:
        break

    elif ch == 1:
        n = int(input("Enter number: "))

        if n <= 1:
            print("Not a prime number")
        else:
            factors = []
            for i in range(2, n + 1):
                while n % i == 0:
                    factors.append(i)
                    n //= i

            print("Prime factors:", factors)

    elif ch == 2:
        n = int(input("Enter number: "))
        s = str(n)

        temp = n
        total = 0
        power = len(s)

        while temp > 0:
            digit = temp % 10
            total += digit ** power
            temp //= 10

        if total == n:
            print("Armstrong Number")
        else:
            print("Not Armstrong Number")

        if s == s[::-1]:
            print("Palindrome Number")
        else:
            print("Not Palindrome Number")

    elif ch == 3:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))

        x, y = a, b

        while y != 0:
            x, y = y, x % y

        gcd = abs(x)

        if gcd == 0:
            print("LCM is undefined")
        else:
            lcm = abs(a * b) // gcd
            print("GCD:", gcd)
            print("LCM:", lcm)

    elif ch == 4:
        rows = int(input("Enter rows: "))

        for i in range(1, rows + 1):
            for j in range(1, i + 1):
                print(j, end=" ")
            print()

    elif ch == 5:
        pass

    else:
        print("Invalid choice!")
        continue
