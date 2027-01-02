import art

def add(n1, n2):
    return n1 + n2
def subtract(n1,n2):
    return n1-n2
def multiply(n1,n2):
    return n1 * n2
def divide(n1,n2):
    return n1 / n2
dict={'+' , '-' , '*', '/' }
n1=int(input("Enter first no:"))
a=input("Enter the coice:(+,-,* or /)")
n2=int(input("Enter second no:"))
if(a=='+'):
    print(add(n1,n2))
elif(a=='-'):
    print(subtract(n1,n2))
elif(a=='*'):
    print(multiply(n1,n2))
else:
    print(divide(n1,n2))




