#2. Write a program to find factorial of given number using
def factorial(n):
    if(n == 0):
        return 1
    else:
        return n * factorial(n - 1)
n = int(input("Enter any no: "))
print("Factorial: ", factorial(n))