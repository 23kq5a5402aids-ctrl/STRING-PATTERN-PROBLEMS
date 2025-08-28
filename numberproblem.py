# 6. Check if a number is prime or not
num = int(input("enter a number: "))
if num > 1:
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            print("not prime")
            break
    else:
        print("prime")
else:
    print("not prime")

# Output:
enter a number: 7  
prime

enter a number: 10  
not prime




# 7. Find the factorial of a number
num = int(input("enter a number: "))
factorial = 1
if num < 0:
    print("factorial does not exist for negative numbers")
elif num == 0:
    print("factorial is 1")
else:
    for i in range(1, num + 1):
        factorial *= i
    print("factorial is", factorial)

# Output:
enter a number: 5  
factorial is 120

enter a number: -3  
factorial does not exist for negative numbers


# 8. Print the Fibonacci series up to n
n = int(input("enter a number: "))
a, b = 0, 1
count = 0
if n <= 0:
    print("please enter a positive integer")
else:
    while count < n:
        print(a, end=" ")
        a, b = b, a + b
        count += 1

# Output:
enter a number: 6  
0 1 1 2 3 5





# 9. Find the sum of digits of a given number
num = int(input("enter a number: "))
sum_digits = 0
while num > 0:
    digit = num % 10
    sum_digits += digit
    num //= 10
print("sum of digits is", sum_digits)

# Output:
enter a number: 1234  
sum of digits is 10



# 10. Reverse the digits of a given number
num = int(input("enter a number: "))
reverse = 0
while num > 0:
    digit = num % 10
    reverse = reverse * 10 + digit
    num //= 10
print("reversed number is", reverse)

# Output:
enter a number: 1234  
reversed number is 4321
