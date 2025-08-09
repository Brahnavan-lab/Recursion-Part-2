#Sum of n numbers
n = int(input("Give me a random number"))
def sum_of_n_numbers(n):
    if n==0:
        return(0)
    else:
        return(n+sum_of_n_numbers(n-1))
    
x = sum_of_n_numbers(n)
print(x)

#Fibbonaci
k = int(input("Give me a random number"))
def f(k):
    if k==0:
        return(0)
    elif k==1:
        return(1)
    else:
        return(f(k-2)+f(k-1))

b = f(k)
print(b)


