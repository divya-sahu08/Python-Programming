'''
input format
4
4 is even

5
5 is odd
'''


#using modulus
'''
n=int(input())
if n % 2 ==0:
    print(f"{n} is even")
else:
    print(f"{n} is odd")

'''


# without using modulus
'''
n=int(input())
if (n // 2) * 2 == n:
    print(f"{n} is even")
else:
    print(f"{n} is odd")
'''


# using bitwise & 
'''
n=int(input())
if n & 1 == 0:
    print(f"{n} is even")
else:
    print(f"{n} is odd")
'''    


# using bitwise or
'''
n=int(input())
if n | 1 == n+1:
    print(f"{n} is even")
else:
    print(f"{n} is odd")
''' 

# Using shift operator
'''
n=int(input())
if (n>>1)<<1 == n:
    print(f"{n} is even")
else:
    print(f"{n} is odd")
'''

#using list
'''
n=int(input())
l1=["even","odd"] 
print(f"{n}is {l1[n%2]}")   
'''

# using dictionary
n=int(input())
d1={0:'even',1:'odd'}
print(f"{n} is {d1[n%2]}")

